import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Define the new, larger hero section
new_hero = """
<div class="lp-hero-sect" style="display:flex; justify-content:space-between; margin:0 auto; max-width:1400px; padding: 2em 6%; position:relative; overflow:hidden; min-height: calc(100vh - 72px); align-items: center; box-sizing: border-box;">
  <!-- Background Decorations -->
  <img src="https://d2vavb9i0vjxky.cloudfront.net/production/e9d233fb-9c08-4517-8357-587282525862/events/banner-upload/14i86yteikm9lhsn24.webp" style="position:absolute; right: -50px; top: 20px; width: 450px; z-index:0; pointer-events:none; opacity: 0.7;">
  <svg style="position:absolute; right: 350px; top: 100px; width: 280px; height: 280px; z-index:0; pointer-events:none; opacity:0.8;" viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="48" fill="none" stroke="#f1ae13" stroke-width="1.5" stroke-dasharray="5,6" />
  </svg>
  <img src="https://d2vavb9i0vjxky.cloudfront.net/production/e9d233fb-9c08-4517-8357-587282525862/events/banner-upload/14i86yteikm9lhsn24.webp" style="position:absolute; left: -100px; bottom: -20px; width: 320px; z-index:0; transform: scaleX(-1) rotate(45deg); pointer-events:none; opacity: 0.5;">
  
  <div class="lp-hero-text-sec" style="display:flex; flex-direction:column; padding-top:0; position:relative; z-index:1; width:55%;">
    
    <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:32px; font-weight:300; color:#505050; line-height:1; margin-bottom:6px;">
      Launch Your Career in
    </div>
    <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:72px; font-weight:300; color:#505050; line-height:1; margin-bottom:12px; text-transform:uppercase; letter-spacing:-1px;">
      DIGITAL MARKETING
    </div>
    <div style="font-family:'Plus Jakarta Sans', sans-serif; font-size:24px; font-weight:400; color:#505050; margin-bottom:36px;">
      with AI Tools
    </div>
    
    <p class="lp-hero-desc" style="color:#505050; font-family:'Plus Jakarta Sans', sans-serif; font-size:18px; font-weight:400; line-height:1.6; max-width:640px; margin:0 0 28px;">
      Join Kraftshala's FREE live session to discover how you can land high-paying marketing jobs at top brands — with Kraftshala's #1 AI-integrated Marketing Launchpad program.
    </p>
    
    <div class="lp-heo-flex" style="display:flex; flex-direction:column; gap:16px; margin-bottom:2.5em;">
      <div style="display:flex; align-items:flex-start; gap:12px;">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1f9d63" stroke-width="1.5" style="margin-top:2px;"><circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/></svg>
        <span style="color:#505050; font-family:'Plus Jakarta Sans', sans-serif; font-size:18px; font-weight:400;">Date & Time: <span style="font-weight:700; color:#2f2f33;">To Be Announced</span></span>
      </div>
      <div style="display:flex; align-items:flex-start; gap:12px;">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1f9d63" stroke-width="1.5" style="margin-top:2px;"><circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/></svg>
        <span style="color:#505050; font-family:'Plus Jakarta Sans', sans-serif; font-size:18px; font-weight:400;">Duration: <span style="font-weight:700; color:#2f2f33;">~60 Minutes</span></span>
      </div>
      <div style="display:flex; align-items:flex-start; gap:12px;">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1f9d63" stroke-width="1.5" style="margin-top:2px;"><circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/></svg>
        <span style="color:#505050; font-family:'Plus Jakarta Sans', sans-serif; font-size:18px; font-weight:400;">Platform: <span style="font-weight:700; color:#2f2f33;">Zoom (Link on Registration)</span></span>
      </div>
    </div>
    
    <div class="recruiter-container" style="margin-top:0.5em;">
      <h4 class="recruiter-header-desk" style="font-family:'Plus Jakarta Sans', sans-serif; font-size:16px; font-weight:600; color:#505050; margin-bottom:16px; margin-top:0;">Recruiters include world's largest agencies and top brands</h4>
      <div class="mlp-recruiters" style="display:flex; gap:24px; align-items:center; background:#fff; padding:16px 28px; border-radius:14px; box-shadow:0 4px 16px rgba(0,0,0,0.04); border:1px solid #e7e3da; width:fit-content; flex-wrap:wrap;">
        <img src="https://d2vavb9i0vjxky.cloudfront.net/production/453b391a-01f1-4431-a281-8c58470d35bc/events/banner-upload/14i86y1t7m21nana2.png" alt="google" style="height:26px; object-fit:contain;"/>
        <img src="https://d2vavb9i0vjxky.cloudfront.net/production/453b391a-01f1-4431-a281-8c58470d35bc/events/banner-upload/14i86y1t7m21normu.webp" alt="nyka" style="height:26px; object-fit:contain;"/>
        <img src="https://d2vavb9i0vjxky.cloudfront.net/production/453b391a-01f1-4431-a281-8c58470d35bc/events/banner-upload/14i86y1t7m21ntx87.webp" alt="publicis" style="height:26px; object-fit:contain;"/>
        <img src="https://d2vavb9i0vjxky.cloudfront.net/production/453b391a-01f1-4431-a281-8c58470d35bc/events/banner-upload/14i86y1t7m21opoar.webp" alt="tata cliq" style="height:26px; object-fit:contain;"/>
        <img src="https://d2vavb9i0vjxky.cloudfront.net/production/e9d233fb-9c08-4517-8357-587282525862/events/banner-upload/14i86yrvxpm96uo6z4.webp" alt="Mamaearth" style="height:26px; object-fit:contain;"/>
      </div>
    </div>
    
  </div>
  
  <!-- Right Side Floating Card -->
  <div style="width:440px; position:relative; z-index:1;">
    <div class="hero-card" id="register" style="background:#fff; border-radius:12px; overflow:hidden; box-shadow:0 12px 36px rgba(0,0,0,0.06); border:1px solid #e7e3da;">
      <div class="hero-card-top" style="background:#f1ae13; padding:24px; text-align:center;">
        <div style="font-family:'Plus Jakarta Sans', sans-serif; font-weight:700; font-size:20px; color:#fff;">Register for the Free Session</div>
      </div>
      <div class="hero-card-body" style="padding:32px 36px 40px;">
        <div style="font-family:'Plus Jakarta Sans', sans-serif; font-weight:800; font-size:24px; color:#2f2f33; line-height:1.3; margin-bottom:28px; text-align:center;">Free Session: Careers in AI-Led Digital Marketing</div>
        
        <!-- Detail rows -->
        <div style="display:flex; align-items:center; gap:16px; padding:20px 0; border-top:1px solid #f2f2f2; font-family:'Plus Jakarta Sans', sans-serif;">
          <div style="width:40px; height:40px; border:1px solid #eaeaea; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#505050;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="width:20px;"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg></div>
          <div>
            <div style="font-size:14px; color:#7e7e7e; font-weight:500;">Event Date</div>
            <div style="font-size:16px; font-weight:700; color:#2f2f33; margin-top:4px;">Upcoming — Check Luma</div>
          </div>
        </div>
        <div style="display:flex; align-items:center; gap:16px; padding:20px 0; border-top:1px solid #f2f2f2; font-family:'Plus Jakarta Sans', sans-serif;">
          <div style="width:40px; height:40px; border:1px solid #eaeaea; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#505050;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="width:20px;"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg></div>
          <div>
            <div style="font-size:14px; color:#7e7e7e; font-weight:500;">Platform</div>
            <div style="font-size:16px; font-weight:700; color:#2f2f33; margin-top:4px;">Zoom (link via email)</div>
          </div>
        </div>
        <div style="display:flex; align-items:center; gap:16px; padding:20px 0; border-top:1px solid #f2f2f2; font-family:'Plus Jakarta Sans', sans-serif;">
          <div style="width:40px; height:40px; border:1px solid #eaeaea; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#505050;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" style="width:20px;"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg></div>
          <div>
            <div style="font-size:14px; color:#7e7e7e; font-weight:500;">Entry Fee</div>
            <div style="font-size:16px; font-weight:700; color:#2f2f33; margin-top:4px;">Completely Free <span style="display:inline-block; background:#e8f6ee; color:#1f9d63; font-size:11px; font-weight:800; padding:2px 8px; border-radius:100px; margin-left:6px; transform:translateY(-1px);">✓ FREE</span></div>
          </div>
        </div>
        <a href="https://lu.ma/o3dwk15a" target="_blank" rel="noopener" style="display:block; width:100%; background:#f1ae13; color:#fff; font-family:'Plus Jakarta Sans', sans-serif; font-weight:700; font-size:18px; text-align:center; padding:18px; border-radius:100px; text-decoration:none; margin-top:20px; box-shadow:0 4px 12px rgba(241,174,19,0.3); transition:background .2s, color .2s;">
          Register Now on Luma →
        </a>
      </div>
    </div>
  </div>
</div>
"""

start_idx = html.find('<div class="lp-hero-sect"')
end_idx = html.find('<!-- STATS -->')

if start_idx != -1 and end_idx != -1:
    new_content = html[:start_idx] + new_hero + '\n' + html[end_idx:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Replaced successfully.")
else:
    print("Could not find boundaries.")
