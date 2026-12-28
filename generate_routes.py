import os

routes = [
    {
        'slug': 'sirsa-to-delhi-airport-cab',
        'title': 'Sirsa to Delhi Airport Cab Service | 24/7 IGI Terminal 3 Drops - Bhatti Tour & Travel',
        'h1': 'Sirsa to Delhi Airport Cab & Taxi Service',
        'description': 'Book 24/7 dedicated cab from Sirsa to Delhi Airport (IGI T1/T2/T3). Transparent per-km billing: Tata Tiago @ ₹12/km, Maruti Ertiga 7-Seater @ ₹14/km. Call +91-8295863463.',
        'distance': '260 KM',
        'time': '4.5 - 5 Hours (via NH-9)',
        'dest': 'Delhi IGI Airport (T1, T2, T3) & NCR',
        'popular': 'Early morning flight drops, family airport transfers with ample luggage space',
        'keywords': 'sirsa to delhi airport cab, sirsa to delhi taxi fare, igi airport cab from sirsa, sirsa to delhi car rental',
        'faq1_q': 'How much is the taxi fare from Sirsa to Delhi Airport?',
        'faq1_a': 'We charge standard transparent per-km rates: ₹12/km for Tata Tiago (economical) and ₹14/km for Maruti Suzuki Ertiga (spacious 7-seater). For toll tax details or one-way drop queries, please chat directly on WhatsApp (+91-8295863463).',
        'faq2_q': 'Can I book a midnight or early morning pickup from Sirsa?',
        'faq2_a': 'Yes, our 24/7 drivers are available round-the-clock for doorstep pickups in Sirsa to ensure you reach Delhi Airport on time for morning departures.'
    },
    {
        'slug': 'sirsa-to-chandigarh-taxi',
        'title': 'Sirsa to Chandigarh Taxi Service | One-Way & Round Trip Cabs - Bhatti Tour & Travel',
        'h1': 'Sirsa to Chandigarh Taxi & One-Way Cab',
        'description': 'Reliable Sirsa to Chandigarh and Mohali cab service. Verified drivers, sanitized AC cars. Tiago @ ₹12/km, Ertiga @ ₹14/km. Call +91-8295863463 for instant booking.',
        'distance': '240 KM',
        'time': '4.5 Hours',
        'dest': 'Chandigarh Sector 17, 43 Bus Stand, Mohali, Panchkula & Airport',
        'popular': 'Hospital visits (PGIMER), University drops, High Court & business meetings',
        'keywords': 'sirsa to chandigarh taxi, sirsa to chandigarh one way cab, sirsa to mohali cab, taxi service sirsa to pgi chandigarh',
        'faq1_q': 'Do you provide hospital drop to PGI Chandigarh from Sirsa?',
        'faq1_a': 'Yes, we provide comfortable hospital drop service to PGIMER Chandigarh with polite drivers who wait during your appointment for same-day return if required.',
        'faq2_q': 'What is the rate per km for Chandigarh?',
        'faq2_a': 'Tata Tiago is ₹12/km and Ertiga 7-Seater is ₹14/km. Toll charges are billed as per actual FASTag receipts.'
    },
    {
        'slug': 'sirsa-to-ludhiana-cab',
        'title': 'Sirsa to Ludhiana Cab Service | 24/7 Outstation Taxi - Bhatti Tour & Travel',
        'h1': 'Sirsa to Ludhiana Cab & Outstation Taxi',
        'description': 'Comfortable taxi from Sirsa to Ludhiana via Bathinda / Barnala. Clean Ertiga 7-seater and Tiago. Rates from ₹12/km. Call +91-8295863463 or chat on WhatsApp.',
        'distance': '190 KM',
        'time': '3.5 - 4 Hours',
        'dest': 'Ludhiana City, Clock Tower, DMC Hospital, PAU & Industrial Area',
        'popular': 'Business visits, textile market trips, hospital drops & family functions',
        'keywords': 'sirsa to ludhiana cab, sirsa to ludhiana taxi, outstation cab sirsa to punjab, taxi from sirsa to dmc ludhiana',
        'faq1_q': 'What is the fastest route from Sirsa to Ludhiana?',
        'faq1_a': 'We take the smooth Bathinda-Barnala highway route, taking approx. 3.5 to 4 hours with safe driving.',
        'faq2_q': 'Can we book a 7-seater Ertiga for family travel?',
        'faq2_a': 'Yes, Maruti Suzuki Ertiga 7-Seater is available at ₹14/km with spacious legroom and rooftop luggage carrier if needed.'
    },
    {
        'slug': 'sirsa-to-salasar-balaji-cab',
        'title': 'Sirsa to Salasar Balaji Cab | Darshan Same-Day Return Taxi - Bhatti Tour & Travel',
        'h1': 'Sirsa to Salasar Balaji & Khatu Shyam Ji Cab',
        'description': 'Pilgrimage taxi from Sirsa to Salasar Dham and Khatu Shyam Ji. Spacious Maruti Ertiga for families. Transparent ₹12-₹14/km rate. Call +91-8295863463.',
        'distance': '215 KM',
        'time': '4 Hours',
        'dest': 'Salasar Dham, Sujangarh, Khatu Shyam Ji & Rajasthan Temples',
        'popular': 'Family pilgrimage, weekend darshan, same-day round trips with comfortable halts',
        'keywords': 'sirsa to salasar cab, sirsa to salasar balaji taxi, sirsa to khatu shyam cab, family taxi to salasar from sirsa',
        'faq1_q': 'Do you offer same-day return darshan packages?',
        'faq1_a': 'Yes, we specialize in same-day family darshan trips to Salasar Balaji and Khatu Shyam Ji with experienced drivers familiar with Rajasthan temple timings.',
        'faq2_q': 'What are the charges for Salasar trip?',
        'faq2_a': 'Charges are simple: ₹12/km for Tata Tiago and ₹14/km for Maruti Ertiga. Chat with us on WhatsApp (+91-8295863463) to plan your itinerary.'
    },
    {
        'slug': 'sirsa-railway-station-taxi',
        'title': 'Sirsa Railway Station Taxi & Local Pickups | 24/7 Cab Service - Bhatti Tour & Travel',
        'h1': '24/7 Sirsa Railway Station & Local Taxi Service',
        'description': 'Immediate 24/7 cab pickup at Sirsa Railway Station & Bus Stand. Local city drops, hospital emergencies, and village transfers across Sirsa district. Call +91-8295863463.',
        'distance': 'Local City & District',
        'time': 'Instant Doorstep Dispatch (10-15 mins)',
        'dest': 'Sirsa Junction (SSA), Bus Stand, Civil Hospital, Mini Secretariat, Rania, Ellenabad, Dabwali',
        'popular': 'Train arrivals/departures, late-night emergencies, wedding guests & local travel',
        'keywords': 'sirsa railway station taxi, cab service near sirsa station, local taxi sirsa, 24/7 cab near me sirsa',
        'faq1_q': 'How quickly can a taxi reach Sirsa Railway Station?',
        'faq1_a': 'Our cabs are stationed within Sirsa city, allowing our chauffeurs to arrive at Sirsa Junction or Bus Stand within 10 to 15 minutes of your call.',
        'faq2_q': 'Do you provide local hospital and night emergency pickups?',
        'faq2_a': 'Yes! Our phone line +91-8295863463 operates 24/7 round-the-clock for urgent local pickups anywhere in Sirsa.'
    }
]

template = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="keywords" content="{keywords}">
  <meta name="author" content="Bhatti Tour and Travel">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="https://bhatti-tour-and-travel-56dz.vercel.app/{slug}">

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://bhatti-tour-and-travel-56dz.vercel.app/{slug}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://bhatti-tour-and-travel-56dz.vercel.app/ertiga.webp">
  <meta property="og:locale" content="en_IN">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="https://bhatti-tour-and-travel-56dz.vercel.app/ertiga.webp">

  <!-- BreadcrumbList Schema -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {{
        "@type": "ListItem",
        "position": 1,
        "name": "Home",
        "item": "https://bhatti-tour-and-travel-56dz.vercel.app/"
      }},
      {{
        "@type": "ListItem",
        "position": 2,
        "name": "{h1}",
        "item": "https://bhatti-tour-and-travel-56dz.vercel.app/{slug}"
      }}
    ]
  }}
  </script>

  <!-- TaxiService & LocalBusiness Schema -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "TaxiService",
    "name": "Bhatti Tour and Travel - {h1}",
    "image": "https://bhatti-tour-and-travel-56dz.vercel.app/ertiga.webp",
    "@id": "https://bhatti-tour-and-travel-56dz.vercel.app/{slug}#service",
    "url": "https://bhatti-tour-and-travel-56dz.vercel.app/{slug}",
    "telephone": "+918295863463",
    "priceRange": "₹",
    "currenciesAccepted": "INR",
    "founder": {{
      "@type": "Person",
      "name": "Sarpreet Singh Bhatti"
    }},
    "hasMap": "https://www.google.com/maps/place/Bhatti+Tour+and+Travel+-+Cab+Service+in+Sirsa./data=!4m2!3m1!1s0x0:0xf93f6405220a2583",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "Moriwala",
      "addressLocality": "Sirsa",
      "addressRegion": "Haryana",
      "postalCode": "125060",
      "addressCountry": "IN"
    }},
    "geo": {{
      "@type": "GeoCoordinates",
      "latitude": 29.5320,
      "longitude": 75.0318
    }},
    "areaServed": ["Sirsa", "Haryana", "Delhi", "Chandigarh", "Punjab", "Rajasthan"]
  }}
  </script>

  <!-- FAQPage Schema -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
      {{
        "@type": "Question",
        "name": "{faq1_q}",
        "acceptedAnswer": {{
          "@type": "Answer",
          "text": "{faq1_a}"
        }}
      }},
      {{
        "@type": "Question",
        "name": "{faq2_q}",
        "acceptedAnswer": {{
          "@type": "Answer",
          "text": "{faq2_a}"
        }}
      }}
    ]
  }}
  </script>

  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.json">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap"></noscript>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/lucide@latest" defer></script>

  <style>
    body {{
      background-color: #0b0b0e;
      color: #f3f4f6;
      font-family: 'Plus Jakarta Sans', sans-serif;
      -webkit-tap-highlight-color: transparent;
      overflow-x: hidden;
    }}
    .font-mono {{ font-family: 'JetBrains Mono', monospace; }}
    button, a.tap-target {{ touch-action: manipulation; min-height: 48px; }}
    details[open] summary svg {{ transform: rotate(180deg); }}
  </style>
</head>
<body class="bg-[#0b0b0e] text-gray-100 antialiased pb-28 md:pb-12">

  <!-- HEADER -->
  <header class="sticky top-0 z-40 bg-[#121217]/95 backdrop-blur-md border-b border-white/10">
    <div class="max-w-4xl mx-auto px-4 h-16 flex items-center justify-between">
      <a href="/" class="flex items-center gap-2.5">
        <div class="w-10 h-10 rounded-xl bg-amber-500/20 border border-amber-500/40 flex items-center justify-center text-amber-400">
          <i data-lucide="car" class="w-5 h-5"></i>
        </div>
        <div>
          <span class="text-base font-extrabold text-white tracking-wide block leading-none">BHATTI</span>
          <span class="text-[10px] text-amber-400 font-semibold tracking-wider uppercase">Tour &amp; Travel &bull; Sirsa</span>
        </div>
      </a>
      <div class="flex items-center gap-2">
        <a href="/" class="text-xs font-bold text-gray-300 hover:text-white px-3 py-2 rounded-lg">All Routes</a>
        <a href="tel:+918295863463" class="tap-target h-10 px-4 rounded-xl bg-amber-500 hover:bg-amber-400 text-black font-extrabold text-xs flex items-center gap-1.5 shadow-md">
          <i data-lucide="phone-call" class="w-4 h-4"></i>
          <span>Call Now</span>
        </a>
      </div>
    </div>
  </header>

  <!-- BREADCRUMBS -->
  <nav class="max-w-4xl mx-auto px-4 pt-4 text-xs text-gray-400 flex items-center gap-2">
    <a href="/" class="hover:text-amber-400">Home</a>
    <span>&rsaquo;</span>
    <span class="text-white font-semibold">{h1}</span>
  </nav>

  <!-- HERO -->
  <main class="max-w-4xl mx-auto px-4 pt-4 space-y-6">
    <div class="p-6 rounded-2xl bg-[#14141a] border border-white/10 space-y-4">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-emerald-400 text-xs font-semibold">
        <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
        <span>Verified Driver Available in Sirsa Now</span>
      </div>

      <h1 class="text-2xl sm:text-3xl font-extrabold text-white leading-tight">
        {h1}
      </h1>

      <p class="text-sm text-gray-300 leading-relaxed">
        {description}
      </p>

      <!-- ROUTE QUICK STATS -->
      <div class="grid grid-cols-2 sm:grid-cols-3 gap-3 pt-2 text-xs">
        <div class="p-3 rounded-xl bg-black/40 border border-white/5">
          <span class="text-gray-400 block">Distance</span>
          <span class="text-amber-400 font-bold text-sm sm:text-base font-mono">{distance}</span>
        </div>
        <div class="p-3 rounded-xl bg-black/40 border border-white/5">
          <span class="text-gray-400 block">Estimated Time</span>
          <span class="text-white font-bold text-sm sm:text-base">{time}</span>
        </div>
        <div class="p-3 rounded-xl bg-black/40 border border-white/5 col-span-2 sm:col-span-1">
          <span class="text-gray-400 block">Base Rates</span>
          <span class="text-emerald-400 font-bold text-sm font-mono">₹12 &bull; ₹14 / km</span>
        </div>
      </div>

      <!-- DIRECT CTAs -->
      <div class="flex flex-col sm:flex-row gap-3 pt-2">
        <a href="tel:+918295863463" class="tap-target flex-1 py-3.5 px-6 rounded-xl bg-amber-500 hover:bg-amber-400 text-black font-extrabold text-sm uppercase tracking-wide flex items-center justify-center gap-2 shadow-lg">
          <i data-lucide="phone-call" class="w-5 h-5"></i>
          <span>Call Driver: +91 82958 63463</span>
        </a>
        <a href="https://wa.me/918295863463?text=Hi,%20I%20want%20to%20book%20a%20cab%20for%20{slug}" target="_blank" rel="noopener noreferrer" class="tap-target py-3.5 px-6 rounded-xl bg-green-500 hover:bg-green-600 text-black font-extrabold text-sm uppercase tracking-wide flex items-center justify-center gap-2 shadow-lg">
          <i data-lucide="message-circle" class="w-5 h-5"></i>
          <span>Chat on WhatsApp</span>
        </a>
      </div>
    </div>

    <!-- VEHICLES AVAILABLE FOR THIS ROUTE -->
    <div class="space-y-4">
      <h2 class="text-lg font-bold text-white flex items-center gap-2">
        <i data-lucide="car" class="w-5 h-5 text-amber-400"></i>
        <span>Available Fleet for this Route</span>
      </h2>

      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <!-- Ertiga -->
        <div class="p-5 rounded-2xl bg-[#14141a] border border-white/10 space-y-4">
          <img src="/ertiga.webp" alt="Maruti Suzuki Ertiga 7 Seater Sirsa" class="w-full h-44 object-cover rounded-xl bg-black/50" loading="lazy">
          <div>
            <div class="flex items-center justify-between">
              <h3 class="text-base font-extrabold text-white">Maruti Suzuki Ertiga</h3>
              <span class="px-2.5 py-1 rounded-full bg-amber-500/20 text-amber-400 font-mono font-bold text-xs border border-amber-500/30">₹14 / km</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">7-Seater Premium SUV/MUV &bull; Chilled Dual AC &bull; High Luggage Capacity</p>
          </div>
          <a href="https://wa.me/918295863463?text=Hi,%20I%20want%20to%20book%20Ertiga%20for%20{slug}" target="_blank" rel="noopener noreferrer" class="w-full tap-target py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-black font-bold text-xs uppercase flex items-center justify-center gap-2">
            <span>Book Ertiga for this Route</span>
          </a>
        </div>

        <!-- Tiago -->
        <div class="p-5 rounded-2xl bg-[#14141a] border border-white/10 space-y-4">
          <img src="/tiago.webp" alt="Tata Tiago AC Cab Sirsa" class="w-full h-44 object-cover rounded-xl bg-black/50" loading="lazy">
          <div>
            <div class="flex items-center justify-between">
              <h3 class="text-base font-extrabold text-white">Tata Tiago AC</h3>
              <span class="px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-400 font-mono font-bold text-xs border border-emerald-500/30">₹12 / km</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">4-Seater Compact Hatchback &bull; Chilled AC &bull; Best Economical Highway Ride</p>
          </div>
          <a href="https://wa.me/918295863463?text=Hi,%20I%20want%20to%20book%20Tiago%20for%20{slug}" target="_blank" rel="noopener noreferrer" class="w-full tap-target py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-black font-bold text-xs uppercase flex items-center justify-center gap-2">
            <span>Book Tiago for this Route</span>
          </a>
        </div>
      </div>
    </div>

    <!-- ROUTE HIGHLIGHTS -->
    <div class="p-6 rounded-2xl bg-[#14141a] border border-white/10 space-y-3">
      <h2 class="text-base font-bold text-white">Route Coverage &amp; Details</h2>
      <ul class="text-xs sm:text-sm text-gray-300 space-y-2">
        <li class="flex items-start gap-2"><span class="text-amber-400 font-bold">&bull;</span><span><strong>Primary Destinations:</strong> {dest}</span></li>
        <li class="flex items-start gap-2"><span class="text-amber-400 font-bold">&bull;</span><span><strong>Ideal for:</strong> {popular}</span></li>
        <li class="flex items-start gap-2"><span class="text-amber-400 font-bold">&bull;</span><span><strong>Transparent Billing:</strong> Only pay based on actual trip distance &mdash; no hidden fees or surge pricing.</span></li>
        <li class="flex items-start gap-2"><span class="text-amber-400 font-bold">&bull;</span><span><strong>Pickup Location:</strong> Doorstep pickup from anywhere in Sirsa city or rural sectors.</span></li>
      </ul>
    </div>

    <!-- FAQ SECTION -->
    <div class="space-y-3">
      <h2 class="text-base font-bold text-white">Frequently Asked Questions</h2>
      <details class="p-4 rounded-xl bg-[#14141a] border border-white/10 group cursor-pointer">
        <summary class="flex items-center justify-between font-bold text-white text-xs sm:text-sm list-none">
          <span>{faq1_q}</span>
          <i data-lucide="chevron-down" class="w-4 h-4 text-amber-400"></i>
        </summary>
        <p class="text-xs text-gray-300 pt-3 border-t border-white/5 mt-3 leading-relaxed">{faq1_a}</p>
      </details>

      <details class="p-4 rounded-xl bg-[#14141a] border border-white/10 group cursor-pointer">
        <summary class="flex items-center justify-between font-bold text-white text-xs sm:text-sm list-none">
          <span>{faq2_q}</span>
          <i data-lucide="chevron-down" class="w-4 h-4 text-amber-400"></i>
        </summary>
        <p class="text-xs text-gray-300 pt-3 border-t border-white/5 mt-3 leading-relaxed">{faq2_a}</p>
      </details>
    </div>

    <!-- OTHER POPULAR ROUTES -->
    <div class="p-5 rounded-2xl bg-[#14141a] border border-white/10 space-y-3">
      <h3 class="text-sm font-bold text-amber-400 uppercase tracking-wide">Explore Other Routes from Sirsa</h3>
      <div class="flex flex-wrap gap-2 text-xs">
        <a href="/sirsa-to-delhi-airport-cab" class="px-3 py-1.5 rounded-lg bg-white/5 hover:bg-amber-500/20 text-gray-300 hover:text-white border border-white/10">Sirsa to Delhi Airport</a>
        <a href="/sirsa-to-chandigarh-taxi" class="px-3 py-1.5 rounded-lg bg-white/5 hover:bg-amber-500/20 text-gray-300 hover:text-white border border-white/10">Sirsa to Chandigarh</a>
        <a href="/sirsa-to-ludhiana-cab" class="px-3 py-1.5 rounded-lg bg-white/5 hover:bg-amber-500/20 text-gray-300 hover:text-white border border-white/10">Sirsa to Ludhiana</a>
        <a href="/sirsa-to-salasar-balaji-cab" class="px-3 py-1.5 rounded-lg bg-white/5 hover:bg-amber-500/20 text-gray-300 hover:text-white border border-white/10">Sirsa to Salasar Balaji</a>
        <a href="/sirsa-railway-station-taxi" class="px-3 py-1.5 rounded-lg bg-white/5 hover:bg-amber-500/20 text-gray-300 hover:text-white border border-white/10">Sirsa Railway Station</a>
      </div>
    </div>
  </main>

  <!-- MOBILE STICKY BOTTOM ACTION BAR -->
  <div class="fixed bottom-0 inset-x-0 z-50 p-2.5 bg-[#0e0e12]/95 backdrop-blur-md border-t border-white/10 sm:hidden">
    <div class="grid grid-cols-2 gap-2">
      <a href="tel:+918295863463" class="tap-target py-3 rounded-xl bg-amber-500 text-black font-extrabold text-xs uppercase tracking-wide flex items-center justify-center gap-2">
        <i data-lucide="phone-call" class="w-4 h-4"></i>
        <span>Call Now</span>
      </a>
      <a href="https://wa.me/918295863463?text=Hi,%20I%20want%20to%20book%20a%20cab%20for%20{slug}" target="_blank" rel="noopener noreferrer" class="tap-target py-3 rounded-xl bg-green-500 text-black font-extrabold text-xs uppercase tracking-wide flex items-center justify-center gap-2">
        <i data-lucide="message-circle" class="w-4 h-4"></i>
        <span>WhatsApp</span>
      </a>
    </div>
  </div>

  <script>
    document.addEventListener('DOMContentLoaded', () => {{
      if (window.lucide) {{
        window.lucide.createIcons();
      }}
    }});
  </script>
</body>
</html>"""

out_dir = r"C:\Users\snavr\.gemini\antigravity\scratch\bhatti-tour-and-travel\public"
for r in routes:
    content = template.format(**r)
    file_path = os.path.join(out_dir, f"{r['slug']}.html")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {file_path}")

print("All 5 route landing pages generated successfully!")
