from pptx import Presentation

# Create a new PowerPoint presentation
prs = Presentation()

# Define slide titles and content
slides_content = [
    ("An Easy Introduction to Cloud Computing",
     ["Simple guide for beginners",
      "Understand the 'cloud' without tech jargon",
      "Everyday examples you already know"]),
    
    ("What is 'The Cloud,' Really?",
     ["The cloud = computers you rent, not own",
      "Store files, run apps, use services online",
      "Like renting storage instead of buying a hard drive"]),
    
    ("The World Before the Cloud",
     ["Companies owned big, expensive servers",
      "Everything ran only on office computers",
      "Hard to share and access from outside"]),
    
    ("Why Use the Cloud? The Big Benefits",
     ["Save money: no need to buy big servers",
      "Access anywhere: just need internet",
      "Pay only for what you use"]),
    
    ("The 3 Main 'Flavors' of Cloud",
     ["SaaS: Software you just use (like Netflix, Gmail)",
      "PaaS: A kitchen to cook with, but tools are provided",
      "IaaS: Just raw ingredients—you do everything"]),
    
    ("You're Already Using the Cloud!",
     ["Netflix = streaming movies from the cloud",
      "Google Drive = storing files in the cloud",
      "Spotify = music in the cloud",
      "iCloud = your phone backup in the cloud"]),
    
    ("Types of Clouds (Public, Private, Hybrid)",
     ["Public Cloud: Shared with others, like a bus",
      "Private Cloud: Just for one company, like your own car",
      "Hybrid Cloud: A mix, like taking a taxi sometimes"]),
    
    ("Is the Cloud Safe?",
     ["Big companies use strong security",
      "Safer than your personal laptop in many cases",
      "You still need strong passwords!"]),
    
    ("What's Next? The Future of the Cloud",
     ["Cloud + AI = smarter apps",
      "Cloud connects smart devices (IoT)",
      "Everything becoming 'on-demand'"]),
    
    ("Summary & Questions",
     ["Cloud = renting computers instead of owning",
      "Benefits: cost, flexibility, pay-as-you-go",
      "Types: SaaS, PaaS, IaaS + public/private/hybrid",
      "You’re already using it daily!"])
]

# Add slides
for title, content_points in slides_content:
    slide_layout = prs.slide_layouts[1]  # Title and Content layout
    slide = prs.slides.add_slide(slide_layout)
    title_placeholder = slide.shapes.title
    content_placeholder = slide.placeholders[1]
    
    # Set title
    title_placeholder.text = title
    
    # Add bullet points
    content_placeholder.text = ""
    for point in content_points:
        p = content_placeholder.text_frame.add_paragraph()
        p.text = point
        p.level = 0

# Save presentation
prs.save("Introduction_to_Cloud_Computing.pptx")
print("✅ Presentation created: Introduction_to_Cloud_Computing.pptx")
