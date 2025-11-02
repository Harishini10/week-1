import cv2
import os
import matplotlib.pyplot as plt

def process_images(folder_path, output_folder):
    # Create output folder if it doesn’t exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Get all image files
    image_files = [f for f in os.listdir(folder_path) if f.endswith(('.jpg', '.png', '.jpeg'))]

    for img_name in image_files:
        img_path = os.path.join(folder_path, img_name)
        img = cv2.imread(img_path)

        if img is None:
            print(f"❌ Could not read {img_name}")
            continue

        # --- Step 1: Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # --- Step 2: Apply Gaussian Blur
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        # --- Step 3: Detect edges
        edges = cv2.Canny(blur, 100, 200)

        # --- Step 4: Save outputs
        base_name = os.path.splitext(img_name)[0]
        gray_path = os.path.join(output_folder, f"{base_name}_gray.jpg")
        edges_path = os.path.join(output_folder, f"{base_name}_edges.jpg")

        cv2.imwrite(gray_path, gray)
        cv2.imwrite(edges_path, edges)

        # --- Step 5: Show visualization (optional)
        plt.figure(figsize=(10, 4))
        plt.subplot(1, 3, 1)
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        plt.title("Original")
        plt.axis("off")

        plt.subplot(1, 3, 2)
        plt.imshow(gray, cmap="gray")
        plt.title("Grayscale")
        plt.axis("off")

        plt.subplot(1, 3, 3)
        plt.imshow(edges, cmap="gray")
        plt.title("Edges")
        plt.axis("off")

        plt.tight_layout()
        plt.show()

        print(f"✅ Processed & saved: {gray_path}, {edges_path}")
