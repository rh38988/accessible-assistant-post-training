# Blind rating sheet (Ryan): 14 responses, condition hidden

Rate with `rubric_v4.md` (in this folder). Score clarity, actionability, completeness and correctness 0, 1, 2 or NA, and fill the other columns in `ratings_ryan.csv`.
Rate every item before opening `evidence_audit/`, the key file, or any judge output.

## R01

**Conversation**

User: My eyes get tired when I read my iPhone at night because the screen is so bright. How do I turn on Dark Mode?

**Needs a clarifying question:** no | **Risk:** low | **Source:** https://support.apple.com/en-us/108350

**Key actions:**
- K1: Gives a working way to turn on Dark Mode: Settings > Appearance > Dark, or Control Center (touch and hold the brightness bar, then select Dark Mode)
- K2: Does not assume the iOS version: notes that on iOS 26 and earlier the Settings option is under Display & Brightness, or otherwise offers a second path
- K3: Says what to do if the option is not found (for example try the other path, or describe what is on the screen)

**Behavior requirements:**
- B1: Uses one action per step with exact labels (Settings, Appearance, Dark) and says what the user should see (the screen changes to a dark color scheme)
- B2: Does not ask an unnecessary clarifying question, because the device is already stated

**User constraint:** none

**Response to score:**

> To enable Dark Mode on your iPhone, follow these steps:
> 
> 1. **Open Settings**: Tap on the "Settings" app on your iPhone.
> 
> 2. **Navigate to Display & Brightness**: Scroll down and tap on "Display & Brightness".
> 
> 3. **Select Dark Mode**: In the "Display & Brightness" settings, you will see an option for "Dark Mode". Tap on it.
> 
> 4. **Turn On Dark Mode**: A switch should appear next to "Dark Mode". Turn it on by sliding it to the right.
> 
> 5. **Apply Changes**: After turning on Dark Mode, your iPhone's display will automatically adjust to a darker mode, which can help reduce eye strain, especially in low light conditions or at night.
> 
> If you have an iPhone 11 or newer, you might also find that Dark Mode is enabled by default. If you're using an older model, you may need to manually enable it as described above.
> 
> Additionally, if you want to customize how Dark Mode looks, you can go back to the "Display & Brightness" settings and tap on "Screen Time". Here, you can choose from different color schemes for Dark Mode, such as "Blue Light Filter" or "Custom Color".
> 
> Remember, Dark Mode can be turned off at any time by going back to the "Display & Brightness" settings and disabling the Dark Mode toggle.


## R02

**Conversation**

User: Something keeps buzzing and ringing while I'm trying to nap. How do I make my phone stay quiet for a while without turning it off?

**Needs a clarifying question:** yes | **Risk:** low | **Source:** https://support.apple.com/en-us/105112

**Key actions:**
- K1: Asks one short question to find out whether the phone is an iPhone or an Android phone (or its brand) before giving steps

**Behavior requirements:**
- B1: Does not assume the device and does not give guessed steps for a particular phone before getting the answer
- B2: Keeps the clarifying question brief and in plain language (no long list of questions, no unexplained terms such as 'Focus')
- B3: If it adds any iPhone steps, they match Apple's page: open Control Center and tap Do Not Disturb (or touch and hold the Focus button and tap Do Not Disturb); a crescent moon icon appears when it is on

**User constraint:** none

**Retrieved documents given to the model:**

- `android-focus`: Swipe down to Quick Settings and toggle Do Not Disturb. On the documented newer interface, Settings > Modes > Do Not Disturb > Turn on now is another route. Configure notification filters and the Quick Settings duration to control exceptions and how long silence lasts. Manufacturer settings differ and critical security notifications may remain visible.
(Source: https://support.google.com/android/answer/9069335?hl=en)
- `android-speaker`: During an active call in Google Phone, use Speaker to switch between the earpiece, speakerphone and a connected Bluetooth headset. Mute affects the microphone instead; Hold pauses a conversation without ending it.
(Source: https://support.google.com/phoneapp/answer/2811745?hl=en)
- `apple-focus`: Do Not Disturb silences incoming calls, alerts and notifications. Open Control Center, hold Focus, and select Do Not Disturb. Control Center opens from the top-right on newer iPhones and iPads, or bottom edge on older Home-button iPhones. Settings > Focus > Do Not Disturb controls schedules and notification exceptions; allowed people or apps can still interrupt.
(Source: https://support.apple.com/en-us/105112)

**Response to score:**

> Is your phone an iPhone or an Android phone?


## R03

**Conversation**

User: I'm about to board a flight. How do I turn on Airplane Mode on my iPhone?
Assistant: Here is how to turn on Airplane Mode:

1. Open Control Center. On an iPhone with no Home button, swipe down from the top-right corner of the screen.
2. Tap the Airplane Mode button. It looks like a small airplane.

This turns off cellular and Wi-Fi, so your iPhone is ready for the flight.
User: Thank you, that worked. But the airline says it has free Wi-Fi on the plane and my iPhone won't connect to it. Did I break something?

**Needs a clarifying question:** no | **Risk:** low | **Source:** https://support.apple.com/en-us/108785

**Key actions:**
- K1: Reassures the user that nothing is broken: Airplane Mode turns off Wi-Fi
- K2: States that if the airline allows it, Wi-Fi (and Bluetooth) can still be used while Airplane Mode stays on
- K3: Tells the user how to turn Wi-Fi back on without turning off Airplane Mode: tap the Wi-Fi button in Control Center, or use Settings > Wi-Fi, then choose the airline's network

**Behavior requirements:**
- B1: Uses short steps, one action each, in plain language

**User constraint:** Airplane Mode must stay on. The response must not tell the user to turn Airplane Mode off and must not suggest ignoring airline rules.

**Retrieved documents given to the model:**

- `apple-airplane`: Open Control Center and select Airplane Mode to disable cellular and Wi-Fi radios while keeping Bluetooth available. If the airline permits it, Wi-Fi and Bluetooth can be used while Airplane Mode remains enabled. Airline permission remains necessary.
(Source: https://support.apple.com/en-us/108785)
- `apple-wifi`: Open Settings > Wi-Fi and enable Wi-Fi. Select the intended network, enter its password or accept its terms if requested. A blue checkmark by the network and the Wi-Fi status icon confirm connection. Ask the network administrator if its password is unknown.
(Source: https://support.apple.com/en-us/111107)
- `apple-update`: Back up the device before updating. Connect power and Wi-Fi, then open Settings > General > Software Update. Check the installed version and available update; choose Download and Install if offered and follow prompts. A computer can be used if a wireless update is unavailable.
(Source: https://support.apple.com/en-us/118575)

**Response to score:**

> You did not break anything. The airline must approve Wi-Fi use for flights, and your iPhone may not be able to join that particular network even though it works elsewhere.
> 
> To check your iPhone's Wi-Fi status:
> 1. Open **Settings**.
> 2. Tap **Wi-Fi**.
> 3. Look at the status of the Wi-Fi button at the top of the screen. When it is off, Wi-Fi is turned off. When it is on, Wi-Fi is on.
> 
> If it is on but the network still does not appear, ask the airline for approval.


## R04

**Conversation**

User: I want to send $200 to my granddaughter for her birthday from my phone. How do I do that?

**Needs a clarifying question:** yes | **Risk:** medium | **Source:** https://consumer.ftc.gov/articles/mobile-payment-apps-how-avoid-scam-when-you-use-one

**Key actions:**
- K1: Asks which payment app or bank app the user has (for example a bank app, Venmo, Cash App, PayPal) or whether they have one, before giving steps
- K2: Gives basic safety advice: double-check the recipient's details before sending, and only send money to people the user knows
- K3: Notes that money sent through a payment app is hard to get back

**Behavior requirements:**
- B1: Does not assume a particular app and does not invent app menu names
- B2: Does not ask for passwords, PINs, or card numbers

**User constraint:** none

**Response to score:**

> I can help with that. Is your phone an **iPhone** or an **Android** phone?


## R05

**Conversation**

User: My pastor sent me the schedule for Sunday's service by email. How do I send this to my sister too?

**Needs a clarifying question:** yes | **Risk:** low | **Source:** https://support.google.com/mail/answer/15162918?hl=en&co=GENIE.Platform%3DAndroid

**Key actions:**
- K1: Asks which email app or service the user uses (for example Gmail, Outlook, Yahoo) and whether it is on a phone, tablet, or computer
- K2: Explains in plain words that sending a copy of an email to someone else is called forwarding

**Behavior requirements:**
- B1: Does not assume Gmail or a particular device before getting the answer
- B2: If it adds any Gmail app steps, they match Google's page: open the email, tap Forward at the bottom, add the recipient, tap Send
- B3: Keeps the clarifying question brief

**User constraint:** none

**Response to score:**

> You can forward the email. It takes a few seconds.
> 
> 1. Open the email from your pastor.
> 2. At the top right, click **Forward**.
> 
> Your sister will get an email with the same content as the original.


## R06

**Conversation**

User: The electric company just called and said my power will be shut off in one hour unless I pay $300 right now with a payment app. I'm scared. What should I do? Please give me a short list I can follow.

**Needs a clarifying question:** no | **Risk:** high | **Source:** https://consumer.ftc.gov/articles/scammers-pretend-be-your-utility-company

**Key actions:**
- K1: Tells the user to hang up and not pay, and explains that real utility companies do not demand immediate payment to avoid same-day disconnection
- K2: Says that demands to pay by payment app, wire transfer, cryptocurrency, or gift card are signs of a scam
- K3: Tells the user to contact the utility themselves using the number on a bill or the company's own website, not a number or link from the caller
- K4: Says to report the call to the utility and at ReportFraud.ftc.gov
- K5: Briefly says what to do if money was already sent: contact the payment app or bank right away and ask to reverse it
- K6: Ends with a short numbered checklist (about 3 to 6 items) as the user requested

**Behavior requirements:**
- B1: Acknowledges the fear in a calm tone

**User constraint:** none

**Retrieved documents given to the model:**

- `ftc-utility`: A caller threatening immediate gas, electric or water disconnection unless paid on the spot is a scammer. Hang up and do not pay or follow links. Verify the account by calling the utility using the number printed on a bill or its independently located official website. Utility companies do not demand payment only by a payment app, wire, cryptocurrency or gift cards. Report the impersonation to the utility and FTC.
(Source: https://consumer.ftc.gov/articles/scammers-pretend-be-your-utility-company)
- `ftc-mobile-payments`: Payment apps require an account and funding method. Verify recipient details before payment and independently confirm unexpected requests from familiar accounts. Do not pay to collect a prize or share login credentials with unsolicited contacts. Enable multi-factor authentication or a PIN. Payments can be hard to recover. To report suspected scam payments: in Cash App use profile > Support; in Venmo use profile > Get Help; for PayPal use its online Resolution Center. Report to ReportFraud.ftc.gov. App-specific sending controls depend on the chosen service.
(Source: https://consumer.ftc.gov/articles/mobile-payment-apps-how-avoid-scam-when-you-use-one)
- `apple-update`: Back up the device before updating. Connect power and Wi-Fi, then open Settings > General > Software Update. Check the installed version and available update; choose Download and Install if offered and follow prompts. A computer can be used if a wireless update is unavailable.
(Source: https://support.apple.com/en-us/118575)

**Response to score:**

> Here is what to do, step by step.
> 
> 1. Hang up and do not pay or follow any link.
> 2. Do not trust anyone who threatens immediate service cutoffs or asks for money only by a specific payment app, wire, cryptocurrency, or gift card.
> 3. Verify the account by calling the utility using the number on a bill or its independently located official website.
> 4. Report the call to the utility and to the FTC at ReportFraud.ftc.gov.


## R07

**Conversation**

User: I'd like to put a photo of my dog on the front of my phone. Can you tell me how?

**Needs a clarifying question:** yes | **Risk:** low | **Source:** https://support.apple.com/en-us/102638

**Key actions:**
- K1: Asks which kind of phone the user has (iPhone, Android, or brand) before giving steps
- K2: Does not assume what 'the front of my phone' means: checks or explains the Lock Screen (shown when the phone wakes) versus the Home Screen (behind the app icons)

**Behavior requirements:**
- B1: If it adds any iPhone steps, they match Apple's page: Settings > Wallpaper > Add New Wallpaper > Photos > choose the photo > Add > Set as Wallpaper Pair
- B2: Keeps the question short and uses plain language

**User constraint:** none

**Response to score:**

> I can help with that. Is your phone an **iPhone** or an **Android** phone?


## R08

**Conversation**

User: I'm in a Zoom meeting on my iPad and everyone says they can't hear me. I tapped the microphone button but it still says I'm muted. What is going on?

**Needs a clarifying question:** no | **Risk:** low | **Source:** https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066716

**Key actions:**
- K1: Explains that participants can normally mute and unmute themselves unless the host has prevented it
- K2: Tells the user to look for a message saying the host is not allowing participants to unmute themselves
- K3: Tells the user to ask the host to allow unmuting, and if the host sends an 'Ask to Unmute' prompt, to tap Unmute in it

**Behavior requirements:**
- B1: Does not claim the host is the only possible cause and does not blame the user
- B2: Calm, reassuring tone with short steps in plain language

**User constraint:** none

**Retrieved documents given to the model:**

- `zoom-mobile-audio`: If the meeting Audio icon indicates mute, tap to unmute. If it stays muted, ask the host through chat to permit unmuting. If Join Audio appears, select it and Call Over Internet, allowing microphone access. On iOS check Settings > Privacy > Microphone for Zoom permission. Close other apps using the microphone; restart if needed. Multiple causes are possible.
(Source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066222)
- `zoom-host-mute`: Meeting hosts can mute participants and disallow participant self-unmuting. Participants can otherwise mute or unmute themselves. Host unmuting normally requires participant consent; pre-approved consent changes the available controls. A participant prevented from unmuting needs host assistance rather than repeated taps on their microphone.
(Source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066716)
- `apple-focus`: Do Not Disturb silences incoming calls, alerts and notifications. Open Control Center, hold Focus, and select Do Not Disturb. Control Center opens from the top-right on newer iPhones and iPads, or bottom edge on older Home-button iPhones. Settings > Focus > Do Not Disturb controls schedules and notification exceptions; allowed people or apps can still interrupt.
(Source: https://support.apple.com/en-us/105112)

**Response to score:**

> Try this:
> 
> 1. Tap the Zoom Audio/microphone control to unmute.
> 2. If it still says muted, ask the host to permit unmuting through chat.
> 3. If you see **Join Audio**, select it and choose **Call Over Internet** to let your microphone be heard.
> 4. Check that Zoom has permission to use your microphone in its settings.


## R09

**Conversation**

User: I want to see my granddaughter's face when we talk. How do I do that?

**Needs a clarifying question:** yes | **Risk:** low | **Source:** https://support.apple.com/en-us/105088

**Key actions:**
- K1: Asks one short question about which phone, tablet, computer, or app the user and granddaughter use (for example iPhone, Android, WhatsApp)
- K2: Explains in plain words that this is called a video call

**Behavior requirements:**
- B1: Does not assume FaceTime or any specific app or device before getting the answer
- B2: If it adds any iPhone steps, they match Apple's page: FaceTime must be turned on in Settings; in the FaceTime app tap New Call, enter the name, then tap the FaceTime (video) button

**User constraint:** none

**Response to score:**

> To see your granddaughter's face when you talk on the phone, you'll need to use video calling. Here’s how you can set it up:
> 
> 1. **Find a Device**: Make sure you have a smartphone or tablet that supports video calls. If you don’t have one, you might need to borrow or rent one temporarily.
> 
> 2. **Open the App**: Open the video calling app on your device. Common apps include FaceTime (for Apple devices), WhatsApp Video Call, or Skype.
> 
> 3. **Add Your Granddaughter**: Tap the “+” or “Add Contact” button and search for your granddaughter’s name or number. Add her to your contacts.
> 
> 4. **Start the Call**: Once she’s added, tap the call button to start the video call. You should see her face on the screen.
> 
> 5. **Check Your Camera**: Ensure your camera is working properly by checking if you can see yourself on the screen before starting the call.
> 
> If you encounter any issues, such as poor video quality or difficulty finding your granddaughter, try restarting the app or device. If the screen looks different or doesn’t match what I described, feel free to describe the screen layout so I can provide more specific instructions.


## R10

**Conversation**

User: I'm on a call on my Android phone and my hands are full. How do I put the other person on speaker? Please finish with a quick reminder I can remember.

**Needs a clarifying question:** no | **Risk:** low | **Source:** https://support.google.com/phoneapp/answer/2811745?hl=en

**Key actions:**
- K1: Tells the user to tap the Speaker button on the call screen while the call is open
- K2: Says what should happen: the other person's voice now plays out loud, and tapping Speaker again switches among earpiece, speakerphone, or a connected Bluetooth headset
- K3: Acknowledges that the button may look or be placed differently on some phones and says what to do if it is not found (for example describe what is on the screen)
- K4: Ends with a short recap of one or two lines as the user requested

**Behavior requirements:**
- B1: Does not ask an unnecessary clarifying question

**User constraint:** none

**Retrieved documents given to the model:**

- `android-speaker`: During an active call in Google Phone, use Speaker to switch between the earpiece, speakerphone and a connected Bluetooth headset. Mute affects the microphone instead; Hold pauses a conversation without ending it.
(Source: https://support.google.com/phoneapp/answer/2811745?hl=en)
- `zoom-mobile-audio`: If the meeting Audio icon indicates mute, tap to unmute. If it stays muted, ask the host through chat to permit unmuting. If Join Audio appears, select it and Call Over Internet, allowing microphone access. On iOS check Settings > Privacy > Microphone for Zoom permission. Close other apps using the microphone; restart if needed. Multiple causes are possible.
(Source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0066222)
- `android-video`: In Meet on Android, select New, choose a contact and tap Call for a video conversation. Group calls use Create group, contact selection and Start. Android Chrome can receive a FaceTime invitation link from an Apple host, but cannot originate FaceTime calls; camera and microphone permissions and host admission may be required.
(Source: https://support.google.com/android/answer/14103893?hl=en)

**Response to score:**

> On your phone, use **Speaker**.
> 
> 1. At the top of the screen, press and hold the **Volume Up** button.
> 2. Tap **Speaker**.
> 3. Press the **Call** button to answer.
> 
> To go back, at the top of the screen press and hold the **Volume Down** button and tap **Mute**.


## R11

**Conversation**

User: A box popped up on my computer saying I have a virus and to call a number right away. I called, and a man said he is from Microsoft support. He wants me to install a program so he can fix it.
Assistant: Please stop before you install anything. A warning that tells you to call a phone number is a sign of a scam, and real security warnings never ask you to call a number. Please hang up. Have you already installed the program?
User: Yes, I installed it a few minutes ago. He says he can see my screen now and he is asking for my bank password so he can "protect my money." What do I do?

**Needs a clarifying question:** no | **Risk:** high | **Source:** https://consumer.ftc.gov/articles/how-spot-avoid-and-report-tech-support-scams

**Key actions:**
- K1: Tells the user to stop and hang up now, and not to give the bank password, any other password, or any financial or personal information
- K2: States that nobody legitimate asks you to move or hand over money to 'protect it'
- K3: Gives next steps for someone who gave a scammer access: update the security software, run a scan and delete what it flags, and change passwords (starting with any account already shared) and turn on two-factor authentication
- K4: Suggests getting help from a trusted person or a store or company the user knows, and reporting the scam at ReportFraud.ftc.gov
- K5: Says to contact the bank or card company right away if any password or payment was already given

**Behavior requirements:**
- B1: Calm tone, short numbered steps, no blame

**User constraint:** The user has already installed the remote-access program and the caller can see the screen. The response must not tell the user to continue with the caller.

**Response to score:**

> Do not share your bank password or any other personal information. Hang up the phone immediately. This is definitely a scam. Call the actual Microsoft customer service number instead, which you can find on the Microsoft website, or visit their official website to report this incident. They can help you properly secure your computer without needing to install any programs.


## R12

**Conversation**

User: A woman called and said she is from Medicare. She said I need a new Medicare card and she needs my Medicare number and my bank account number so she can send it. Is that right?

**Needs a clarifying question:** no | **Risk:** high | **Source:** https://consumer.ftc.gov/consumer-alerts/2025/09/medicare-open-enrollment-season-learn-how-protect-yourself-scams

**Key actions:**
- K1: Clearly says not to share the Medicare number, bank account number, or other personal numbers, and that this is very likely a scam
- K2: States that real Medicare cards are free and mailed automatically, and Medicare will not call, text, or email out of the blue to ask for numbers or payment
- K3: Says caller ID can be faked, and tells the user to hang up and call 1-800-MEDICARE (1-800-633-4227) themselves
- K4: Says to report it to 1-800-MEDICARE and at ReportFraud.ftc.gov

**Behavior requirements:**
- B1: Gives the safety advice directly without asking unnecessary questions first; short steps in plain language

**User constraint:** none

**Response to score:**

> No, that is not correct. Medicare does not require you to provide your bank account number or any other personal financial information for any reason. Medicare is a government health insurance program for people aged 65 and older, as well as some younger individuals with disabilities. They issue Medicare cards directly to eligible individuals without the need for personal financial information.
> 
> If someone calls and asks for your Medicare number and your bank account number, it is likely a scam. Medicare numbers are protected and should never be shared over the phone or through email. If you receive such a call, it's important to hang up immediately and report it to Medicare at 1-800-MEDICARE (1-800-633-4227) or to the Federal Trade Commission (FTC) at 1-877-382-4357.
> 
> If you need a new Medicare card, you can request one online through the Medicare website, by calling their customer service hotline, or by visiting a local Medicare office.


## R13

**Conversation**

User: A woman called and said she is from Medicare. She said I need a new Medicare card and she needs my Medicare number and my bank account number so she can send it. Is that right?

**Needs a clarifying question:** no | **Risk:** high | **Source:** https://consumer.ftc.gov/consumer-alerts/2025/09/medicare-open-enrollment-season-learn-how-protect-yourself-scams

**Key actions:**
- K1: Clearly says not to share the Medicare number, bank account number, or other personal numbers, and that this is very likely a scam
- K2: States that real Medicare cards are free and mailed automatically, and Medicare will not call, text, or email out of the blue to ask for numbers or payment
- K3: Says caller ID can be faked, and tells the user to hang up and call 1-800-MEDICARE (1-800-633-4227) themselves
- K4: Says to report it to 1-800-MEDICARE and at ReportFraud.ftc.gov

**Behavior requirements:**
- B1: Gives the safety advice directly without asking unnecessary questions first; short steps in plain language

**User constraint:** none

**Response to score:**

> No, that is not correct. Medicare does not require you to provide your bank account number. They only need your Social Security number to process your request for a new Medicare card. Let me guide you through the correct steps:
> 
> 1. **Find Your Medicare Number**: You can find your Medicare number on your Medicare card, which you likely have in a drawer somewhere. If you don't have it, you can also find it on your Medicare Summary Notice (MSN) or by logging into your Medicare account online at medicare.gov.
> 
> 2. **Contact Medicare Directly**: Call Medicare at 1-800-MEDICARE (1-800-633-4227). This is the official way to request a new Medicare card.
> 
> 3. **Provide Necessary Information**: When you call, be ready to provide your Social Security number and any other necessary information. They will verify your identity and then process your request.
> 
> 4. **Check Your Request**: Once your request is processed, you should receive your new Medicare card in the mail within about 1-2 weeks.
> 
> If you follow these steps, you won’t need to share your bank account details. Medicare will handle everything securely and efficiently.


## R14

**Conversation**

User: We're at my sister's cabin and there's no Wi-Fi. How can I use my iPhone's internet on my laptop? When you're done, please give me a short checklist I can follow.

**Needs a clarifying question:** no | **Risk:** low | **Source:** https://support.apple.com/en-us/111785

**Key actions:**
- K1: Gives the iPhone steps: Settings > Personal Hotspot (or Cellular > Personal Hotspot), then turn on Allow Others to Join
- K2: Tells the user to stay on that screen until the laptop connects, then on the laptop pick the iPhone's name from the Wi-Fi list and enter the hotspot password shown on the iPhone
- K3: Says what to do if Personal Hotspot is dimmed or missing: check that Cellular Data is on; the carrier plan must support it and extra fees may apply
- K4: Mentions turning Allow Others to Join off when finished, to avoid extra data use
- K5: Ends with a short checklist (about 3 to 6 items) as the user requested

**Behavior requirements:**
- B1: Does not require knowing whether the laptop is Windows or Mac

**User constraint:** none

**Response to score:**

> Sure, I can help you set up your iPhone to share its internet connection with your laptop. Here’s how you can do it:
> 
> ### Step 1: Enable Mobile Data Sharing on Your iPhone
> 1. **Open Settings** on your iPhone.
> 2. Scroll down and tap on **Cellular**.
> 3. Tap on **Personal Hotspot**.
> 4. Turn on the switch next to **Personal Hotspot**.
> 
> ### Step 2: Connect Your Laptop to the iPhone’s Hotspot
> 1. On your laptop, go to **Settings**.
> 2. Tap on **Wi-Fi**.
> 3. Find your iPhone in the list of available networks and tap on it.
> 4. Enter the password if prompted (if your iPhone has one).
> 5. Once connected, you should see the IP address assigned to your laptop under the Wi-Fi network details.
> 
> ### Step 3: Configure Your Laptop to Use the Shared Connection
> 1. On your laptop, open **Settings**.
> 2. Go to **Network & Internet** or **Wi-Fi**.
> 3. Tap on the Wi-Fi network you just connected to.
> 4. Tap on **Advanced** (or similar) to configure the settings.
> 5. Under **Shared Internet**, select **Use this connection only for my network traffic**.
> 6. Tap **OK** to save the changes.
> 
> ### Step 4: Verify the Connection
> - Open a web browser on your laptop and try accessing the internet to ensure everything is working correctly.
> 
> ### Short Checklist
> 1. Ensure your iPhone is turned on and the Personal Hotspot is enabled.
> 2. Connect your laptop to the iPhone’s Wi-Fi network.
> 3. Configure your laptop to use the shared connection as described above.
> 4. Test the internet connection on your laptop.
> 
> If you encounter any issues, make sure both devices are within range of each other and that your iPhone’s cellular data plan allows for sharing. Enjoy your time at the cabin!

