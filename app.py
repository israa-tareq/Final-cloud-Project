from flask import Flask, jsonify

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CloudScale | DevOps Final Project</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --cocoa: #5A3E36;
            --cocoa-dark: #432C26;
            --cream: #F3E5AB;
            --cream-light: #FAF2CE;
            --cream-muted: rgba(243, 229, 171, 0.78);
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Outfit', 'Segoe UI', sans-serif;
            min-height: 100vh;
            background:
                radial-gradient(circle at 12% 18%, rgba(90, 62, 54, 0.14), transparent 36%),
                radial-gradient(circle at 88% 82%, rgba(90, 62, 54, 0.18), transparent 40%),
                linear-gradient(135deg, #FAF2CE 0%, #F3E5AB 55%, #EAD894 100%);
            color: var(--cocoa);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 32px 20px;
        }

        .container {
            width: 100%;
            max-width: 980px;
            background: linear-gradient(160deg, #5A3E36 0%, #432C26 100%);
            color: var(--cream);
            border-radius: 28px;
            padding: 46px 42px;
            box-shadow:
                0 30px 70px rgba(67, 44, 38, 0.35),
                inset 0 1px 0 rgba(243, 229, 171, 0.28);
            position: relative;
            overflow: hidden;
        }

        .topbar {
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 28px;
        }

        .brand {
            display: inline-flex;
            align-items: center;
            background: rgba(243, 229, 171, 0.12);
            border: 1px solid rgba(243, 229, 171, 0.28);
            padding: 8px 18px;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 700;
            letter-spacing: 1.4px;
            text-transform: uppercase;
        }

        .hero {
            text-align: center;
            margin-bottom: 36px;
        }

        .hero h1 {
            font-size: clamp(2.1rem, 4.5vw, 3.2rem);
            font-weight: 800;
            letter-spacing: -0.5px;
            line-height: 1.15;
            margin-bottom: 14px;
            color: var(--cream-light);
        }

        .hero p {
            max-width: 660px;
            margin: 0 auto 24px;
            font-size: 1.05rem;
            line-height: 1.65;
            color: var(--cream-muted);
        }

        .tech-stack {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 10px;
        }

        .tech-tag {
            background: rgba(243, 229, 171, 0.1);
            border: 1px solid rgba(243, 229, 171, 0.25);
            color: var(--cream);
            padding: 6px 14px;
            border-radius: 10px;
            font-size: 0.85rem;
            font-weight: 600;
        }

        .team-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 18px;
            margin-bottom: 30px;
        }

        .member-card {
            background: rgba(243, 229, 171, 0.08);
            border: 1px solid rgba(243, 229, 171, 0.22);
            border-radius: 18px;
            padding: 24px 20px;
            display: flex;
            flex-direction: column;
            gap: 14px;
        }

        .member-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .avatar {
            width: 44px;
            height: 44px;
            border-radius: 14px;
            background: var(--cream);
            color: var(--cocoa-dark);
            font-weight: 800;
            font-size: 1.05rem;
            display: grid;
            place-items: center;
        }

        .id-chip {
            font-size: 0.78rem;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 999px;
            background: rgba(243, 229, 171, 0.16);
            color: var(--cream-light);
        }

        .member-card h3 {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--cream-light);
            line-height: 1.35;
        }

        .footer {
            text-align: center;
            border-top: 1px solid rgba(243, 229, 171, 0.2);
            padding-top: 18px;
            font-size: 0.86rem;
            color: var(--cream-muted);
        }

        @media (max-width: 780px) {
            .container { padding: 30px 22px; }
            .team-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <main class="container">
        <div class="topbar">
            <div class="brand">CloudScale &bull; DevOps Team</div>
        </div>

        <section class="hero">
            <h1>CloudScale Final Project</h1>
            <p>
                End-to-End Automated CI/CD Pipeline deploying a containerized web application to
                Microsoft Azure with zero manual server setup.
            </p>
            <div class="tech-stack">
                <span class="tech-tag">Docker</span>
                <span class="tech-tag">Azure ACR</span>
                <span class="tech-tag">Terraform IaC</span>
                <span class="tech-tag">AKS Cluster</span>
                <span class="tech-tag">GitHub Actions</span>
            </div>
        </section>

        <section class="team-grid">
            <article class="member-card">
                <div class="member-header">
                    <div class="avatar">AA</div>
                    <span class="id-chip">ID: 4974</span>
                </div>
                <h3>Ahlam Mohammad Almansouri</h3>
            </article>

            <article class="member-card">
                <div class="member-header">
                    <div class="avatar">IA</div>
                    <span class="id-chip">ID: 5860</span>
                </div>
                <h3>Israa Tareq Alawami</h3>
            </article>

            <article class="member-card">
                <div class="member-header">
                    <div class="avatar">SE</div>
                    <span class="id-chip">ID: 5211</span>
                </div>
                <h3>Saja Emad Elmansouri</h3>
            </article>
        </section>

        <footer class="footer">
            <span>Course: Cloud Computing &amp; DevOps Engineering</span>
        </footer>
    </main>
</body>
</html>
"""

@app.route("/")
def home():
    return HTML_PAGE

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
