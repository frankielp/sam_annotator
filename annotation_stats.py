#!/usr/bin/env python3
"""
Statistics and analysis tool for annotations
"""

import json
from pathlib import Path
from collections import defaultdict
import argparse

def analyze_scene(scene_name):
    """Analyze annotations for a scene"""
    
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    scene_dir = labels_dir / scene_name
    
    if not scene_dir.exists():
        print(f"Error: No annotations found for {scene_name}")
        return None
    
    json_files = list(scene_dir.glob("*.json"))
    
    if len(json_files) == 0:
        return {
            'scene': scene_name,
            'images': 0,
            'objects': 0,
            'categories': []
        }
    
    total_objects = 0
    category_counts = defaultdict(int)
    images_per_category = defaultdict(set)
    points_stats = []
    
    for json_file in json_files:
        with open(json_file, 'r') as f:
            data = json.load(f)
        
        objects = data.get('objects', [])
        total_objects += len(objects)
        
        for obj in objects:
            category = obj.get('category', 'unknown')
            segmentation = obj.get('segmentation', [])
            
            category_counts[category] += 1
            images_per_category[category].add(json_file.stem)
            points_stats.append(len(segmentation))
    
    return {
        'scene': scene_name,
        'images': len(json_files),
        'objects': total_objects,
        'categories': dict(category_counts),
        'images_per_category': {k: len(v) for k, v in images_per_category.items()},
        'avg_points': sum(points_stats) / len(points_stats) if points_stats else 0,
        'min_points': min(points_stats) if points_stats else 0,
        'max_points': max(points_stats) if points_stats else 0
    }

def print_scene_stats(stats):
    """Print statistics for a scene"""
    
    if not stats:
        return
    
    print(f"\n{'='*60}")
    print(f"Scene: {stats['scene']}")
    print(f"{'='*60}")
    print(f"Annotated Images: {stats['images']}")
    print(f"Total Objects: {stats['objects']}")
    print(f"Unique Categories: {len(stats['categories'])}")
    
    if stats['objects'] > 0:
        print(f"\nObjects per Image: {stats['objects'] / stats['images']:.2f} avg")
        print(f"Points per Object: {stats['avg_points']:.1f} avg, {stats['min_points']} min, {stats['max_points']} max")
    
    print(f"\n{'Category':<25} {'Count':>8} {'Images':>8}")
    print("-" * 60)
    
    for category in sorted(stats['categories'].keys()):
        count = stats['categories'][category]
        images = stats['images_per_category'][category]
        print(f"{category:<25} {count:>8} {images:>8}")

def print_summary(all_stats):
    """Print summary across all scenes"""
    
    total_images = sum(s['images'] for s in all_stats)
    total_objects = sum(s['objects'] for s in all_stats)
    all_categories = set()
    
    for s in all_stats:
        all_categories.update(s['categories'].keys())
    
    print(f"\n{'='*60}")
    print("SUMMARY - All Scenes")
    print(f"{'='*60}")
    print(f"Total Scenes: {len(all_stats)}")
    print(f"Total Images: {total_images}")
    print(f"Total Objects: {total_objects}")
    print(f"Unique Categories: {len(all_categories)}")
    
    if total_images > 0:
        print(f"Average Objects per Image: {total_objects / total_images:.2f}")
    
    # Category distribution across all scenes
    category_totals = defaultdict(int)
    for stats in all_stats:
        for cat, count in stats['categories'].items():
            category_totals[cat] += count
    
    print(f"\n{'Top Categories':<25} {'Total Count':>12}")
    print("-" * 60)
    
    sorted_cats = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
    for category, count in sorted_cats[:20]:  # Top 20
        print(f"{category:<25} {count:>12}")

def compare_with_expected(scene_name, stats):
    """Compare annotated objects with expected classes"""
    
    question_file = Path("/root/Segment3D/2dgaussian-lang/assets/scannet_instance_question.json")
    
    if not question_file.exists():
        return
    
    with open(question_file, 'r') as f:
        questions = json.load(f)
    
    if scene_name not in questions:
        return
    
    expected_classes = set(questions[scene_name].get('classes', []))
    annotated_classes = set(stats['categories'].keys())
    
    print(f"\n{'='*60}")
    print("Comparison with Expected Classes")
    print(f"{'='*60}")
    print(f"Expected Classes: {len(expected_classes)}")
    print(f"Annotated Classes: {len(annotated_classes)}")
    
    missing = expected_classes - annotated_classes
    extra = annotated_classes - expected_classes
    covered = expected_classes & annotated_classes
    
    if missing:
        print(f"\nMissing ({len(missing)}):")
        for cls in sorted(missing):
            print(f"  - {cls}")
    
    if extra:
        print(f"\nExtra ({len(extra)}):")
        for cls in sorted(extra):
            print(f"  - {cls}")
    
    if covered:
        coverage = (len(covered) / len(expected_classes)) * 100
        print(f"\nCoverage: {len(covered)}/{len(expected_classes)} ({coverage:.1f}%)")

def export_csv(all_stats, output_path):
    """Export statistics to CSV"""
    
    import csv
    
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        
        # Header
        writer.writerow(['Scene', 'Images', 'Objects', 'Categories', 'Avg_Objects_Per_Image'])
        
        # Data
        for stats in all_stats:
            writer.writerow([
                stats['scene'],
                stats['images'],
                stats['objects'],
                len(stats['categories']),
                f"{stats['objects'] / stats['images']:.2f}" if stats['images'] > 0 else "0"
            ])
    
    print(f"\nExported to: {output_path}")

def main():
    parser = argparse.ArgumentParser(description='Annotation statistics')
    parser.add_argument('--scene', type=str, help='Specific scene name')
    parser.add_argument('--all', action='store_true', help='Analyze all scenes')
    parser.add_argument('--compare', action='store_true', help='Compare with expected classes')
    parser.add_argument('--export', type=str, help='Export to CSV file')
    
    args = parser.parse_args()
    
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    
    if not labels_dir.exists():
        print("No annotations found")
        return
    
    if args.all:
        # Analyze all scenes
        scenes = sorted([d.name for d in labels_dir.iterdir() if d.is_dir()])
        all_stats = []
        
        for scene in scenes:
            stats = analyze_scene(scene)
            if stats and stats['images'] > 0:
                all_stats.append(stats)
                print_scene_stats(stats)
                
                if args.compare:
                    compare_with_expected(scene, stats)
        
        if all_stats:
            print_summary(all_stats)
            
            if args.export:
                export_csv(all_stats, args.export)
    
    elif args.scene:
        # Analyze specific scene
        stats = analyze_scene(args.scene)
        if stats:
            print_scene_stats(stats)
            
            if args.compare:
                compare_with_expected(args.scene, stats)
    
    else:
        # List available scenes
        scenes = sorted([d.name for d in labels_dir.iterdir() if d.is_dir()])
        
        print("\nAvailable annotated scenes:")
        print("-" * 40)
        
        for scene in scenes:
            json_count = len(list((labels_dir / scene).glob("*.json")))
            print(f"  {scene:20s} - {json_count:3d} images")
        
        print("\nUsage:")
        print("  --scene SCENE_NAME    Analyze specific scene")
        print("  --all                 Analyze all scenes")
        print("  --compare             Compare with expected classes")
        print("  --export FILE.csv     Export to CSV")

if __name__ == "__main__":
    main()

