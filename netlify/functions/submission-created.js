// Runs automatically each time someone submits a form on the site.
// 1) Sends a copy of the request to the owner's personal email.
// 2) Sends the customer a "we got your request" email from the shop's Gmail.
// Needs the Gmail app password in Netlify as GMAIL_APP_PASSWORD (or gmail_app_password).
const nodemailer = require("nodemailer");
const GUSER = "hand2handhandyman@gmail.com";
const OWNER_COPY = "ministerreric@gmail.com";
const GPASS = (process.env.GMAIL_APP_PASSWORD || process.env.gmail_app_password || "").replace(/\s+/g, "");

const LABELS = {
  receipt_no: "Receipt number",
  name: "Name", phone: "Phone", email: "Email", address: "Job address", message: "What needs fixing",
  timeline: "When", preferred_date: "Preferred day", preferred_time: "Preferred time", heard_about: "How they heard about us",
};

function fileUrl(v) {
  if (!v) return "";
  if (typeof v === "string") return /^https?:/.test(v) ? v : "";
  return v.url || "";
}

exports.handler = async (event) => {
  let data = {}, formName = "";
  try {
    const p = JSON.parse(event.body || "{}").payload || {};
    data = p.data || {};
    formName = p.form_name || data["form-name"] || "";
  } catch (e) {}
  if (!GPASS) { console.log("Emails skipped: Gmail app password not set"); return { statusCode: 200, body: "not configured" }; }
  const t = nodemailer.createTransport({ service: "gmail", auth: { user: GUSER, pass: GPASS } });

  if (formName === "job-application") return jobApplication(t, data);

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
      const sent = Object.keys(LABELS).filter((k) => data[k] && k !== "heard_about").map((k) => `${LABELS[k]}: ${data[k]}`);
      const pics = [1, 2, 3, 4, 5].filter((n) => fileUrl(data["photo" + n])).length;
      if (pics) sent.push(`Photos or video sent: ${pics}`);
      const when = new Date().toLocaleString("en-US", { timeZone: "America/Chicago", dateStyle: "long", timeStyle: "short" });
      await t.sendMail({
        from: `"Hand 2 Hand Handyman" <${GUSER}>`,
        to,
        replyTo: GUSER,
        subject: `Your receipt${data.receipt_no ? " " + data.receipt_no : ""}: we got your request - Hand 2 Hand Handyman`,
        text:
`Hi ${first},

Thanks for reaching out to Hand 2 Hand Handyman. We got your request and someone from our shop will call you back soon to talk about your estimate.

YOUR RECEIPT
Received: ${when}
${sent.join("\n")}

This shows we got your request. It is not a bill, and nothing has been charged.

If you have more photos to send, just reply to this email with them attached.

Need us sooner? Call the shop at 281-827-8048.
Monday to Friday 8 AM to 5 PM, Saturday 9 AM to 3 PM.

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


// Job applications from the hiring page get their own emails.
const JOB_LABELS = {
  name: "Name", phone: "Phone", email: "Email", city: "Lives in", trade: "Job wanted", experience: "Years of experience",
  truck: "Own truck", tools: "Own tools", license: "Trade license", drivers_license: "Driver's license",
  start_date: "Can start", hours_wanted: "Hours wanted", pay_wanted: "Pay wanted",
  job1_company: "Last job: company", job1_title: "Last job: position", job1_dates: "Last job: dates", job1_reason: "Last job: why they left",
  job2_company: "Job before: company", job2_title: "Job before: position", job2_dates: "Job before: dates", job2_reason: "Job before: why they left",
  ref1_name: "Reference 1", ref1_phone: "Reference 1 phone", ref2_name: "Reference 2", ref2_phone: "Reference 2 phone",
  message: "About their work", can_work: "18 or older and allowed to work in the U.S.", true_answers: "Says answers are true",
};
async function jobApplication(t, data) {
  const to = String(data.email || "").trim();
  const good = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(to);
  try {
    const lines = Object.keys(JOB_LABELS).filter((k) => data[k]).map((k) => `${JOB_LABELS[k]}: ${data[k]}`);
    const file = fileUrl(data.resume);
    if (file) lines.push("", "Resume or photo:", file);
    await t.sendMail({
      from: `"Hand 2 Hand Handyman Website" <${GUSER}>`,
      to: [GUSER, OWNER_COPY],
      replyTo: good ? to : GUSER,
      subject: `Job application: ${data.trade || "crew"} - ${data.name || "website form"}${data.phone ? " - " + data.phone : ""}`,
      text: `Someone applied for a job on hand2handhandyman.com.\n\n${lines.join("\n")}`,
    });
    console.log("Application copy sent");
  } catch (e) { console.log("Application copy failed:", e.message); }
  try {
    if (good) {
      const first = String(data.name || "").trim().split(/\s+/)[0] || "there";
      await t.sendMail({
        from: `"Hand 2 Hand Handyman" <${GUSER}>`,
        to,
        replyTo: GUSER,
        subject: "We got your application - Hand 2 Hand Handyman",
        text:
`Hi ${first},

Thank you for applying to work with Hand 2 Hand Handyman. We got your application and we'll read it at the office. If it looks like a fit, we'll call you to talk about the job, the pay and the hours.

If you have a resume or photos of your work to send, just reply to this email with them attached.

Questions? Call 281-827-8048.
Monday to Friday 8 AM to 5 PM, Saturday 9 AM to 3 PM.

Hand 2 Hand Handyman
8455 Will Clayton Pkwy, Humble, TX 77338
hand2handhandyman.com`,
      });
      console.log("Applicant reply sent");
    }
  } catch (e) { console.log("Applicant reply failed:", e.message); }
  return { statusCode: 200, body: "done" };
}
