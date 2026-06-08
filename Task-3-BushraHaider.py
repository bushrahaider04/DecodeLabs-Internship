# -*- coding: utf-8 -*-
"""
Created on Mon Jun  8 16:16:00 2026

@author: MRLAPTOP
"""

# -*- coding: utf-8 -*-
"""
Created on Mon Jun  8 15:22:35 2026

@author: Waseem Haider
"""

"""
Project 3: AI Recommendation Logic - Tech Stack Recommender
Batch: 2026 | Powered by DecodeLabs

This implementation follows the 4-step pipeline:
1. Ingestion - Capture user inputs
2. Scoring - Calculate Cosine Similarity with TF-IDF weights
3. Sorting - Rank items by similarity
4. Filtering - Return Top-N recommendations
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os
# ============================================
# ============================================
# STEP 1: DATA PREPARATION
# ============================================
# ============================================

def create_sample_dataset():
    
    data = {
        'job_role': [
            'Data Scientist',
            'DevOps Engineer', 
            'Backend Developer',
            'Frontend Developer',
            'Cloud Architect',
            'Machine Learning Engineer',
            'Data Analyst',
            'Full Stack Developer',
            'Security Engineer',
            'Database Administrator'
        ],
        'skills': [
            'Python SQL Machine Learning Data Analysis Statistics',
            'AWS Docker Kubernetes CI/CD Jenkins Terraform',
            'Java Python SQL APIs Spring Boot Microservices',
            'JavaScript HTML CSS React Vue.js Angular',
            'AWS Azure GCP Cloud Computing DevOps Docker',
            'Python TensorFlow PyTorch Neural Networks Deep Learning',
            'Excel SQL Python Tableau Data Visualization',
            'JavaScript Python React Node.js MongoDB Express',
            'Cybersecurity Python Networking AWS Linux',
            'SQL Oracle PostgreSQL MongoDB Performance Tuning'
        ]
    }
    
    df = pd.DataFrame(data)
    df.to_csv('raw_skills.csv', index=False)
    print("✅ Sample dataset 'raw_skills.csv' created successfully!")
    return df


def load_dataset():
    """Loads the dataset from CSV or creates it if missing"""
    if not os.path.exists('raw_skills.csv'):
        return create_sample_dataset()
    return pd.read_csv('raw_skills.csv')


# ============================================
# STEP 2: TF-IDF VECTORIZATION
# ============================================

def prepare_feature_vectors(df):
    """
    Transforms text-based skills into TF-IDF weighted vectors.
    This implements the mathematical mechanics described in the PDF:
    
    TF = (Count of term t in document d) / (Total terms in document d)
    IDF = log(Total Documents / Documents with term t)
    """
    # Initialize TF-IDF Vectorizer
    tfidf_vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words='english',
        token_pattern=r'\b[a-zA-Z]+\b'  # Matches words only
    )
    
    # Transform skills text into TF-IDF matrix
    # Each row represents a job role, each column represents a skill feature
    tfidf_matrix = tfidf_vectorizer.fit_transform(df['skills'])
    
    return tfidf_vectorizer, tfidf_matrix


# ============================================
# STEP 3: SIMILARITY ENGINE
# ============================================

def calculate_cosine_similarity(user_vector, item_vectors):
    """
    Computes Cosine Similarity between user preferences and all job roles.
    
    Cosine Similarity formula: cos(θ) = (A · B) / (||A|| ||B||)
    
    Returns scores between 0 and 1 where:
    - 1.0: Perfect alignment
    - 0.0: No common characteristics
    """
    return cosine_similarity(user_vector, item_vectors).flatten()


# ============================================
# STEP 4: RECOMMENDATION PIPELINE
# ============================================

def build_recommendation_pipeline():
    """Main pipeline for the Tech Stack Recommender"""
    
    print("=" * 60)
    print("  TECH STACK RECOMMENDER ENGINE")
    print("  AI-Powered Career Path Matcher")
    print("=" * 60)
    
    # -------------------------------------------------
    # STEP 1: Load Data and Prepare Vectors
    # -------------------------------------------------
    df = load_dataset()
    print(f"\n📊 Loaded {len(df)} job roles from dataset\n")
    
    tfidf_vectorizer, tfidf_matrix = prepare_feature_vectors(df)
    feature_names = tfidf_vectorizer.get_feature_names_out()
    print(f"🔧 Extracted {len(feature_names)} unique skill features\n")
    
    # -------------------------------------------------
    # STEP 2: INGESTION - Capture User Inputs
    # -------------------------------------------------
    print("📝 Enter your skills (minimum 3):")
    print("   (e.g., Python, Cloud, Automation, SQL, Docker)")
    print("   Type 'done' when finished\n")
    
    user_skills = []
    while len(user_skills) < 3:
        skill = input(f"Skill {len(user_skills) + 1}: ").strip()
        if skill.lower() == 'done' and len(user_skills) >= 3:
            break
        if skill:
            user_skills.append(skill)
            print(f"   ✓ Added: {skill}")
    
    # Convert user skills to a single string for vectorization
    user_skills_text = ' '.join(user_skills)
    print(f"\n✅ User Skills: {', '.join(user_skills)}")
    
    # -------------------------------------------------
    # STEP 3: SCORING - Calculate Similarity
    # -------------------------------------------------
    # Transform user input into TF-IDF vector using the same vocabulary
    user_vector = tfidf_vectorizer.transform([user_skills_text])
    
    # Calculate cosine similarity against all job roles
    similarity_scores = calculate_cosine_similarity(user_vector, tfidf_matrix)
    
    # -------------------------------------------------
    # STEP 4: SORTING - Rank by Similarity
    # -------------------------------------------------
    # Create DataFrame with job roles and their similarity scores
    results_df = pd.DataFrame({
        'job_role': df['job_role'],
        'skills_required': df['skills'],
        'similarity_score': similarity_scores
    })
    
    # Sort in descending order (highest similarity first)
    results_df = results_df.sort_values('similarity_score', ascending=False)
    
    # -------------------------------------------------
    # STEP 5: FILTERING - Return Top-N Recommendations
    # -------------------------------------------------
    top_n = 3
    top_recommendations = results_df.head(top_n)
    
    print("\n" + "=" * 60)
    print(f"  🏆 TOP {top_n} RECOMMENDATIONS")
    print("=" * 60)
    
    for idx, row in top_recommendations.iterrows():
        score = row['similarity_score']
        # Format score as percentage
        percentage = f"{score * 100:.1f}%" if score > 0 else "0.0%"
        
        # Visual indicator for match strength
        match_strength = "⭐" * int(score * 5) if score > 0.2 else ""
        
        print(f"\n  {match_strength} #{idx + 1}: {row['job_role']}")
        print(f"     Match: {percentage}")
        print(f"     Required Skills: {row['skills_required']}")
    
    # -------------------------------------------------
    # Bonus: Show all matches with scores
    # -------------------------------------------------
    print("\n" + "=" * 60)
    print("  📊 ALL JOB ROLES (Sorted by Match)")
    print("=" * 60)
    
    for idx, row in results_df.iterrows():
        score = row['similarity_score']
        if score > 0:
            print(f"  {row['job_role']:25s} → {score:.3f}")
    
    return top_recommendations, results_df


# ============================================
# COLD START HANDLING
# ============================================

def cold_start_fallback():
    """
    Handles the Cold Start problem for new users with no preferences.
    
    Strategies from PDF:
    1. Trending Fallback: Recommend popular/trending items
    2. Onboarding Survey: Ask for initial preferences
    """
    print("\n" + "=" * 60)
    print("  ❄️ COLD START HANDLER")
    print("=" * 60)
    
    # Trending Fallback: Recommend top job roles based on popularity
    trending_jobs = [
        "Data Scientist",
        "DevOps Engineer", 
        "Machine Learning Engineer",
        "Cloud Architect",
        "Full Stack Developer"
    ]
    
    print("\n📈 Trending Job Roles (Popular Fallback):")
    for i, job in enumerate(trending_jobs[:3], 1):
        print(f"  #{i}: {job}")
    
    print("\n💡 Tip: Run the recommender with at least 3 skills for personalized matches!")


# ============================================
# MAIN EXECUTION
# ============================================

if __name__ == "__main__":
    try:
        # Run the main recommendation pipeline
        recommendations, all_results = build_recommendation_pipeline()
        
        # Check if all scores are zero (Cold Start scenario)
        if all_results['similarity_score'].max() == 0:
            print("\n⚠️ No matches found! This might be a Cold Start scenario.")
            cold_start_fallback()
            
        print("\n" + "=" * 60)
        print("  ✨ Recommendation Engine Complete")
        print("  Thank you for using DecodeLabs AI")
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n\n👋 Program terminated by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please ensure you have installed required packages:")
        print("  pip install pandas numpy scikit-learn")


# ============================================
# ADDITIONAL UTILITY FUNCTIONS
# ============================================

def demo_mode():
    """
    Demo mode with predefined input to showcase functionality
    """
    print("\n" + "=" * 60)
    print("  🎯 DEMO MODE - Quick Test")
    print("=" * 60)
    
    # Predefined user skills
    demo_skills = ["Python", "Machine Learning", "SQL"]
    print(f"\n📝 Demo User Skills: {', '.join(demo_skills)}")
    
    # Load data
    df = load_dataset()
    tfidf_vectorizer, tfidf_matrix = prepare_feature_vectors(df)
    
    # Vectorize demo input
    demo_text = ' '.join(demo_skills)
    user_vector = tfidf_vectorizer.transform([demo_text])
    
    # Calculate similarities
    scores = calculate_cosine_similarity(user_vector, tfidf_matrix)
    
    # Display top 3
    results = pd.DataFrame({
        'job_role': df['job_role'],
        'similarity_score': scores
    }).sort_values('similarity_score', ascending=False)
    
    print("\n🏆 Top 3 Recommendations:")
    for idx, row in results.head(3).iterrows():
        print(f"  #{idx + 1}: {row['job_role']} → {row['similarity_score']:.3f}")
    
    return results

# Uncomment to run demo mode
# demo_mode()