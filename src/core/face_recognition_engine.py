"""
Face Recognition Engine
Handles face detection, encoding, and recognition
"""

import cv2
import numpy as np
import face_recognition
import os
from typing import List, Tuple, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class FaceRecognitionEngine:
    """Manages face recognition operations"""
    
    def __init__(self, dataset_path: str, cascade_path: Optional[str] = None):
        """
        Initialize face recognition engine
        
        Args:
            dataset_path: Path to directory containing face images
            cascade_path: Path to Haar Cascade XML file (optional)
        """
        self.dataset_path = Path(dataset_path)
        self.cascade_path = cascade_path
        self.known_face_encodings = []
        self.known_face_names = []
        self._load_known_faces()
        
    def _load_known_faces(self) -> None:
        """Load and encode all known faces from dataset"""
        if not self.dataset_path.exists():
            logger.error(f"Dataset path {self.dataset_path} does not exist")
            return
            
        image_files = list(self.dataset_path.glob("*.jpg")) + \
                     list(self.dataset_path.glob("*.jpeg")) + \
                     list(self.dataset_path.glob("*.png"))
        
        logger.info(f"Loading {len(image_files)} face images...")
        
        for image_path in image_files:
            try:
                # Load image
                image = cv2.imread(str(image_path))
                if image is None:
                    logger.warning(f"Could not load image: {image_path}")
                    continue
                
                # Convert BGR to RGB
                rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                
                # Get face encodings
                encodings = face_recognition.face_encodings(rgb_image)
                
                if encodings:
                    self.known_face_encodings.append(encodings[0])
                    # Get name from filename (without extension)
                    name = image_path.stem
                    self.known_face_names.append(name)
                    logger.info(f"Loaded encoding for: {name}")
                else:
                    logger.warning(f"No face found in image: {image_path}")
                    
            except Exception as e:
                logger.error(f"Error processing {image_path}: {e}")
        
        logger.info(f"Encoding complete. Loaded {len(self.known_face_names)} faces")
    
    def recognize_faces(self, frame: np.ndarray, 
                       scale: float = 0.25) -> List[Tuple[str, Tuple[int, int, int, int]]]:
        """
        Recognize faces in a frame
        
        Args:
            frame: Input frame (BGR format)
            scale: Scale factor for faster processing
            
        Returns:
            List of tuples containing (name, (x1, y1, x2, y2))
        """
        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=scale, fy=scale)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        # Find faces in frame
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
        
        recognized_faces = []
        
        for face_encoding, face_location in zip(face_encodings, face_locations):
            # Compare with known faces
            matches = face_recognition.compare_faces(
                self.known_face_encodings, face_encoding
            )
            face_distances = face_recognition.face_distance(
                self.known_face_encodings, face_encoding
            )
            
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index].upper()
                    
                    # Scale back face location
                    top, right, bottom, left = face_location
                    top = int(top / scale)
                    right = int(right / scale)
                    bottom = int(bottom / scale)
                    left = int(left / scale)
                    
                    recognized_faces.append((name, (left, top, right, bottom)))
        
        return recognized_faces
    
    def draw_recognition_results(self, frame: np.ndarray, 
                                 recognized_faces: List[Tuple[str, Tuple[int, int, int, int]]]) -> np.ndarray:
        """
        Draw bounding boxes and names on frame
        
        Args:
            frame: Input frame
            recognized_faces: List of recognized faces with locations
            
        Returns:
            Frame with annotations
        """
        for name, (left, top, right, bottom) in recognized_faces:
            # Draw rectangle around face
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            
            # Draw label background
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 255, 0), cv2.FILLED)
            
            # Draw name
            cv2.putText(frame, name, (left + 6, bottom - 6), 
                       cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
        
        return frame
    
    def get_known_faces_count(self) -> int:
        """Get the number of known faces loaded"""
        return len(self.known_face_names)
