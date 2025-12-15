import os
import glob
import sys
import argparse
from tqdm import tqdm

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from app.services import InferenceService

def evaluate_folder(input_dir):
    print(f"🚀 Starting Batch Evaluation on: {input_dir}")
    print("-" * 50)
    
    # Initialize Service
    try:
        service = InferenceService()
    except Exception as e:
        print(f"❌ Failed to initialize inference service: {e}")
        return

    # Find PDFs
    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
    if not pdf_files:
        print(f"⚠️ No PDF files found in {input_dir}")
        return

    print(f"Found {len(pdf_files)} PDF files.")
    
    results = {}
    
    for pdf_path in tqdm(pdf_files):
        filename = os.path.basename(pdf_path)
        try:
            # Process
            result = service.process_file(pdf_path)
            pred_class = result['predicted_class']
            confidence = result['confidence']
            
            results[filename] = {
                'class': pred_class,
                'confidence': confidence
            }
            
            # Simple print (tqdm handles progress bar)
            # tqdm.write(f"{filename}: {pred_class} ({confidence:.2f})")
            
        except Exception as e:
            results[filename] = {'error': str(e)}
            # tqdm.write(f"❌ Error processing {filename}: {e}")

    # Summary Report
    print("\n" + "=" * 50)
    print("📝 EVALUATION REPORT")
    print("=" * 50)
    
    class_counts = {}
    
    for filename, res in results.items():
        if 'error' in res:
            print(f"❌ {filename}: Error - {res['error']}")
            continue
            
        cls = res['class']
        conf = res['confidence']
        class_counts[cls] = class_counts.get(cls, 0) + 1
        
        print(f"📄 {filename:<30} | {cls:<25} | Conf: {conf:.2f}")

    print("-" * 50)
    print("📊 Aggregate Results:")
    for cls, count in class_counts.items():
        print(f"   - {cls}: {count}")
    print("=" * 50)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=str, default="data/raw/kardia", help="Directory containing PDFs")
    args = parser.parse_args()
    
    if not os.path.exists(args.dir):
        print(f"❌ Directory {args.dir} does not exist.")
    else:
        evaluate_folder(args.dir)
