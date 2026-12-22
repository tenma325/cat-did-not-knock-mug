"""The Cat Clearly Did Not Knock Over That Mug.

The defence rests its case on a single square picture. An
orange and white tabby sits bolt upright on a kitchen table
in warm morning light, wide eyed and spotless, wearing the
most innocent expression a cat has ever produced on demand.

Directly beside him the evidence tells a different story: a
decorated coffee mug lies flat on its side, a dark puddle of
coffee is still spreading across the wood, and a neat trail
of coffee paw prints walks away from the spill and stops,
suspiciously, exactly at his clean white feet.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def scene_evidence_summary():
    """List the physical evidence the cat would like ignored."""
    beats = [
        "one mug tipped fully onto its side",
        "one coffee puddle still spreading on the table",
        "a trail of coffee paw prints ending at the cat",
        "one cat sitting far too calmly beside all of it",
    ]
    return "; ".join(beats)


def innocence_report():
    """Summarise the defence the picture is putting forward."""
    return {
        "paws_currently_clean_and_visible": 3,
        "eyes_widened_for_effect": 2,
        "mugs_personally_witnessed_falling": 0,
        "explanations_offered": 0,
        "regret_detected": 0,
    }


def why_the_gag_lands():
    """Note what makes the denial funny at thumbnail size."""
    return "the prints convict him, the face acquits him, and both are in frame"


def breakfast_table_context():
    """Place the crime scene in its ordinary morning setting."""
    details = [
        "a croissant waiting untouched on a side plate",
        "a spoon resting beside the spill, unused",
        "flowers and fruit arranged as if nothing happened",
        "morning light doing its best to keep things cheerful",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {scene_evidence_summary()}")


if __name__ == "__main__":
    main()
