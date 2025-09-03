# import streamlit as st # markdoen, divider


from streamlit import markdown, divider

def main_header():
    paraghraph = """
    Welcome to the AI Free And Fast This tool helps you count characters, words, 
    lines, paragraphs, sentences, reading time, top 10 keywords, and number of unique words to increase your productivity
    """
    markdown(
        f"""
        <h1 style="text-align: center;">Free AI <span style="color: #A78BFA; font-weight: bold;">Character</span> and <span style="color: #A78BFA; font-weight: bold;">Word</span> Counter with <span style="color: #A78BFA; font-weight: bold;">Text to Speech </span>Tool</h1>
        <p style="text-align: center;">{paraghraph}</p>
        """, unsafe_allow_html=True
    )

    divider()

# feedback heading
def feedback_section():
    markdown(
        """
        <h2 style="text-align: center;"><span style="color: #A78BFA; font-weight: bold;">Please Review Our App</span></h2>
        <p style="text-align: center;">Your feedback helps us improve and reach more users.</p>
        """, unsafe_allow_html=True
    )
# footer section
def footer_section():
    markdown(
        """              
        <footer style="position: fixed; bottom: 40px">
            <div style="border-bottom: 1px solid rgba(250, 250, 250, 0.2); margin: 20px 0;"></div>
            <h2 style="text-align: center;">Character Couter by <span style="color: #A78BFA; font-weight: bold;">NextRealm</span></h2>
            <p style="text-align: center;"><b>All Rights Reserved ©<b></p>
        </footer>
        """, unsafe_allow_html=True
    )
# DIY Metric Cards
def metric_cards(type, input):
    markdown(
        f"""
    <div style="padding: 25px; border-radius: 12px; background: #1F1F23; color: white; text-align: left; border: 1px solid #A78BFA;">
        <p style="margin: 0;"><b>🟪 {type}:</b></p>
        <h3 style="margin: 0;">{input}</h2>
    </div>
        """, unsafe_allow_html=True)

def metric_card_for_list(type, input, keyword_list):
    markdown(
        f"""
        <div style="padding: 25px; border-radius: 12px; background: #1F1F23; color: white; text-align: left; border: 1px solid #A78BFA;">
            <p style="margin: 0;"><b>🟪 Keywords:</b></p>
            <h3 style="margin: 0;">Top 10 Keywords</h3>
            <div>
                <ul style="margin: 10px 0;">
                    {keyword_list}
                </ul>
            </div>
            <div style="border-bottom: 1px solid rgba(250, 250, 250, 0.2); margin: 20px 0;"></div>              
            <p style="margin: 0;"><b>🟪 {type}:</b></p>
            <h2 style="margin: 0;">{input}</h2>
        </div>
                """, unsafe_allow_html=True)

def extra_space(intensity):
    if intensity == 1:
        markdown("###### ")
    if intensity == 2:
        markdown("##### ")
    if intensity == 3:
        markdown("#### ")
    if intensity == 4:
        markdown("### ")
    if intensity == 5:
        markdown("## ")
    if intensity == 6:
        markdown("# ")

def contact_header():
    paraghraph = """
    You Can use the all new contact form to send your feedback, suggestions, or any issues you face while using the app. 
    Many FAQs about NextRealm as a whole are answered in the FAQ section, so please check that first. 
    You can reach out to the Developer via the links to all the social media platforms provided below. 
    """
    markdown(
        f"""
        <h1 style="text-align: center;">Thanks For Using Our <span style="color: #A78BFA; font-weight: bold;">Apps</span> 💖</h1>
        <p style="text-align: center;">{paraghraph}</p>
        """, unsafe_allow_html=True
    )

    divider()

# contact form
def contact_form(email):
    markdown(
        f"""
        <form action="https://formsubmit.co/{email}" method="POST">
             <input type="hidden" name="_captcha" value="false">
             <input type="text" name="name" placeholder="Your name" required>
             <input type="email" name="email" placeholder="Your email" required>
             <input type="text" name="_subject" placeholder="subject" required>
             <textarea name="message" placeholder="Your message here"></textarea required>
             <button type="submit">Submit Form</button>
        </form>
        """, unsafe_allow_html=True
    )

def answer_card(answer_text):
    markdown(
        f"""
    <div style="padding: 25px; border-radius: 15px; background: #1F1F23; color: white; text-align: left; border: 1px solid #A78BFA; height: 330px; overflow-y: auto;">
        <p style="margin: 0;">🟪 {answer_text}</p>
    </div>
        """, unsafe_allow_html=True)


description_data = {
    "What exactly is the NextRealm project?": 
    "NextRealm is a brand that focuses on building highly polished, genuinely useful apps that stand out in their category. Whether it’s through features, performance, or design, our apps either outperform competitors or inspire others to create similar versions that don’t quite match up. Every product under NextRealm is made with a strong intent to bring value to users and set a new standard in its space.",
        
    "How many apps have ya'll made so far?": 
    "I’ve worked on many projects before, and each one helped sharpen my skills. I believe in building fast but never compromising quality. My goal is to launch apps that people find helpful, unique, and well-built. I'm also heavily involved in marketing, which takes a chunk of time, but it's necessary to make sure these apps get seen and used by the people who need them most.",
    
    "Is it really safe and can we trust y apps?": 
    "Yes, you can fully trust these apps. Security and privacy are important to me, so I’ve made sure there are no harmful behaviors or privacy risks involved. If the app has ads, they are untargeted and minimal. And for paid features, I use Stripe, one of the most trusted and secure payment processors in the world. I have no bad intentions—just a goal to build great, honest software.",
    
    "Who are the creator behind NextRealm?": 
    "The creator of NextRealm is a solo developer, A young high school student and self-taught programmer with over 50 Python-based projects completed. I’m now focused on building a full-fledged SaaS brand that delivers high-quality products. I work alone—designing, coding, testing, and deploying everything. I believe in learning , and building apps that people genuinely find helpful.",
    
    "What are the mains goals of NextRealm?": 
    "Build Aoos that help people solve real problems or make their day-to-day tasks easier. Each app has its own unique purpose, and I always focus on quality, simplicity, and impact. I enjoy the process of creating tools that I personally would use—and hopefully others find useful too. Beyond anything else, this is about doing what I love and helping people through clean, efficient, and thoughtful software..",
    
    "I like your apps, how can I support you?": 
    "You can support me by using the apps, sharing them with others, and leaving positive reviews. Your feedback is invaluable and helps me improve and reach more users. If you want to go further, consider supporting my work through donations or by purchasing any premium features in the apps. Every bit of support helps keep the project going and allows me to continue building useful software.",
    

    "Where can we contact for support/info?": 
    "Currently There Is only the Contact Form... Soon... We'll get our Social Media Pages YouTube, Instagram and X. And Developer's GitHub & Linkedin Profiles.",
}


def descriptive_content():
    markdown(
        """
        # 📝 Word & Character Counter + TTS Generator

        <div style="padding: 1rem; border-radius: 12px; background-color: #0E0E10; font-size: 1.1rem; line-height: 1.6; border: 1px solid #A78BFA;">

        ✅ <strong>Free. Fast. Beautiful.</strong> — This is your all-in-one **Word/Character/etc Counter** and **TTS Maker** that just works.

        <hr/>

        ## ✨ Why This App?

        <div style="margin-left: 1rem;">
        <ul>
        <li><strong>Best UI/UX:</strong> Clean, distraction-free, and modern design.</li>
        <li><strong>Lightning Fast:</strong> Instant counts and speech generation.</li>
        <li><strong>Minimalist:</strong> No clutter, no confusion — everything is in front of you.</li>
        </ul>
        </div>

        <hr/>

        ## 📊 Features at a Glance

        <div style="margin-left: 1rem;">
        <ul>
        <li>🔤 Character, Word, Line, Sentence, Paragraph count</li>
        <li>⏱️ Estimated Reading Time</li>
        <li>🧠 Unique Words & Top 10 Keywords</li>
        </ul>
        </div>

        <hr/>

        ## 🔊 Text to Speech (TTS)

        <div style="margin-left: 1rem;">
        Generate realistic voice from text in seconds.  
        ✅ <strong>Preview it</strong> · 🎧 <strong>Listen to it</strong> · 📥 <strong>Download it</strong>  
        </div>

        <hr/>

        <p style="text-align: center; font-weight: 600; font-size: 1rem;">
        🚀 Try it once. You’ll never go back to any other tool.
        </p>

        </div>

        """, unsafe_allow_html=True
    )
    