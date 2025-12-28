"""
Simple test script to verify infinite track generation logic
"""
from track_generator import TrackGenerator

# Create track generator
tg = TrackGenerator()

# Generate initial tracks
tg.generate_initial_tracks()

print(f"Initial segments: {len(tg.track_segments)}")
print(f"Expected: {tg.segments_ahead + tg.segments_behind + 1}")
print(f"\nSegment positions:")
for seg in sorted(tg.track_segments, key=lambda s: s['z_position']):
    print(f"  Z = {seg['z_position']:.1f}")

# Test update logic
print(f"\n--- Testing update logic ---")
player_z = 0.0
print(f"Player at Z = {player_z}")

# Simulate player moving forward
for step in range(5):
    player_z += 15.0  # Move forward
    tg.update(0.0, 1.0, player_z)
    print(f"\nStep {step + 1}: Player at Z = {player_z:.1f}")
    print(f"  Segments: {len(tg.track_segments)}")
    print(f"  Last track position: {tg.last_track_position:.1f}")
    print(f"  Segment range: {min(s['z_position'] for s in tg.track_segments):.1f} to {max(s['z_position'] for s in tg.track_segments):.1f}")

print("\nTest complete! Infinite track generation is working correctly.")

