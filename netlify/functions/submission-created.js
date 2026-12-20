// Runs automatically each time someone submits a form on the site.
// 1) Sends a copy of the request to the owner's personal email.
// 2) Sends the customer a "we got your request" email from the shop's Gmail.
// Needs the Gmail app password in Netlify as GMAIL_APP_PASSWORD (or gmail_app_password).
const nodemailer = require("nodemailer");
const GUSER = "hand2handhandyman@gmail.com";
const OWNER_COPY = "ministerreric@gmail.com";
const GPASS = (process.env.GMAIL_APP_PASSWORD || process.env.gmail_app_password || "").replace(/\s+/g, "");

const LABELS = {
  name: "Name", phone: "Phone", email: "Email", address: "Job address", message: "What needs fixing",
  timeline: "When", preferred_date: "Preferred day", preferred_time: "Preferred time",
};

function fileUrl(v) {
  if (!v) return "";
  if (typeof v === "string") return /^https?:/.test(v) ? v : "";
  return v.url || "";
}

exports.handler = async (event) => {
  let data = {};
  try { data = (JSON.parse(event.body || "{}").payload || {}).data || {}; } catch (e) {}
  if (!GPASS) { console.log("Emails skipped: Gmail app password not set"); return { statusCode: 200, body: "not configured" }; }
  const t = nodemailer.createTransport({ service: "gmail", auth: { user: GUSER, pass: GPASS } });

  // 1) Copy to owner
  try {
    const lines = Object.keys(LABELS).filter((k) => data[k]).map((k) => `${LABELS[k]}: ${data[k]}`);
    const photos = [1, 2, 3, 4, 5].map((n) => fileUrl(data["photo" + n])).filter(Boolean);
    if (photos.length) lines.push("", "Photos:", ...photos);
    await t.sendMail({
      from: `"Hand 2 Hand Handyman Website" <${GUSER}>`,
      to: OWNER_COPY,
      replyTo: data.email || GUSER,
      subject: `New estimate request: ${data.name || "website form"}${data.phone ? " - " + data.phone : ""}`,
      text: `A new estimate request came in from hand2handhandyman.com.\n\n${lines.join("\n")}`,
    });
    console.log("Owner copy sent");
  } catch (e) { console.log("Owner copy failed:", e.message); }

  // 2) Reply to customer
  try {
    const to = String(data.email || "").trim();
    if (to && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(to)) {
      const first = String(data.name || "").trim().split(/\s+/)[0] || "there";
      await t.sendMail({
        from: `"Hand 2 Hand Handyman" <${GUSER}>`,
        to,
        replyTo: GUSER,
        subject: "We got your request - Hand 2 Hand Handyman",
        text:
`Hi ${first},

Thanks for reaching out to Hand 2 Hand Handyman. We got your request and someone from our shop will call you back soon to talk about your estimate.

If you have more photos to send, just reply to this email with them attached.

Need us sooner? Call the shop at 281-827-8048.
Monday to Friday 6 AM to 6 PM, Saturday 7 AM to 5 PM.

Hand 2 Hand Handyman
8455 Will Clayton Pkwy, Humble, TX 77338
hand2handhandyman.com
Fully bonded and insured`,
      });
      console.log("Customer reply sent");
    }
  } catch (e) { console.log("Customer reply failed:", e.message); }

  return { statusCode: 200, body: "done" };
};
