#!/usr/bin/env python3
"""Run project training in-process as a fallback for `crewai train`.

Usage:
    python run_local_train.py -n 1
"""
import argparse
import importlib
import sys
import traceback

parser = argparse.ArgumentParser(description="Run project training in-process")
parser.add_argument("-n", "--n-iterations", type=int, default=1, help="Number of training iterations")
parser.add_argument("--resume", default='<test resume>', help="Applicant resume text to pass as input")
args = parser.parse_args()

try:
    # Prefer explicit train() function if provided
    mod = importlib.import_module("jobs_linkedin.main")
except Exception:
    # Fallback to Crew class
    try:
        from jobs_linkedin.crew import JobsLinkedinCrew
        crew = JobsLinkedinCrew().crew()
    except Exception:
        print("ERROR: failed to find training entrypoint (jobs_linkedin.main or JobsLinkedinCrew).", file=sys.stderr)
        traceback.print_exc()
        sys.exit(2)
    else:
        try:
            print(f"Using JobsLinkedinCrew.train() for {args.n_iterations} iterations...")
            crew.train(n_iterations=args.n_iterations, inputs={'applicant_resume': args.resume})
        except Exception:
            print("ERROR: training (Crew) failed", file=sys.stderr)
            traceback.print_exc()
            sys.exit(3)
else:
    train_fn = getattr(mod, "train", None)
    if train_fn is None:
        print("ERROR: jobs_linkedin.main has no 'train' function", file=sys.stderr)
        sys.exit(4)
    try:
        print(f"Using jobs_linkedin.main.train() for {args.n_iterations} iterations...")
        try:
            train_fn(args.n_iterations)
        except TypeError:
            train_fn(n_iterations=args.n_iterations)
    except Exception:
        print("ERROR: training (main.train) failed", file=sys.stderr)
        traceback.print_exc()
        sys.exit(5)

print("\nDone.")
