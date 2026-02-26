You are a senior Django engineer. This repo has a Django starter kit with a deployment pipeline to Render and a standard user authentication system (custom User model extending AbstractUser in apps/accounts).

I am building a campus auto-rickshaw sharing app called **TCE Savari** (TCE சவாரி) for students of Thiagarajar College of Engineering (TCE), Madurai. Create a new Django app named `tcesavari` inside the `apps/` directory and generate the following components.

---

## 1. User Model Changes (apps/accounts/models.py)

Extend the existing custom User model with a `register_number` field:

- `register_number`: CharField (max_length=20, unique=True) for the student's college register number.

Update the signup form (apps/accounts/forms.py) to collect:

- **Username** (existing)
- **Register number** — with placeholder "e.g. 921421104088"
- **College mail ID** — relabel the existing email field as "College mail ID" with placeholder "yourname@tce.edu". Make it required.
- **Password** fields (existing)

Update the signup view redirect and the accounts admin to display the new field.

---

## 2. Models (apps/tcesavari/models.py)

Create a `Ride` model with the following fields:

- `host`: ForeignKey to `settings.AUTH_USER_MODEL` (on_delete=CASCADE, related_name="rides").
- `destination`: CharField (max_length=100) — where the auto is going (e.g., Mattuthavani Bus Stand).
- `departure_time`: DateTimeField.
- `seats_available`: IntegerField (default=2).
- `contact_info`: CharField (max_length=50) — phone number or social handle.
- `created_at`: DateTimeField (auto_now_add=True).

Default ordering by `departure_time` ascending.

---

## 3. Forms (apps/tcesavari/forms.py)

Create a `RideForm` ModelForm excluding the `host` field. Specifics:

- Use `datetime-local` HTML input for `departure_time`.
- Default the departure time to **today at 5:00 PM** (17:00) when the form loads.
- **Validate** that departure time is in the future — reject past dates with a clear error message.
- Sensible placeholders for destination ("e.g. Mattuthavani Bus Stand") and contact info ("Phone or Instagram handle").
- Seats: NumberInput with min=1, max=6.

---

## 4. Views (apps/tcesavari/views.py)

Create four function-based views:

- **ride_list** — Public feed. Only show rides where `departure_time >= now()`. Order by departure_time ascending. Use `select_related("host")`.
- **ride_create** — `@login_required`. Render the RideForm. Auto-assign `request.user` as the host on save. Redirect to ride_list on success.
- **my_rides** — `@login_required`. Show only rides where `host=request.user`, ordered by departure_time descending.
- **ride_delete** — `@login_required`. POST-only. Delete a ride owned by the current user. Redirect to my_rides.

---

## 5. URLs (apps/tcesavari/urls.py)

URL namespace: `tcesavari`

- `/` — ride_list (the public feed)
- `/offer/` — ride_create
- `/my-rides/` — my_rides
- `/my-rides/<int:pk>/delete/` — ride_delete

Wire this into `config/urls.py` at the root path, before the core app include.

---

## 6. Settings

- Add `apps.tcesavari` to `INSTALLED_APPS`.
- Set `TIME_ZONE` to `Asia/Kolkata`.

---

## 7. Templates & Styling

### Branding

- App name in the navbar: **TCE சவாரி** (Tamil only, no English subtext).
- Page titles: "TCE Savari" in English (for browser tabs).
- Footer: "TCE Savari · Auto sharing for TCE, Madurai".
- Header has a subtle gold accent border-bottom (#c8963e).

### Design Aesthetic

Apply a modern, minimal, and infrastructure-oriented design. Strictly avoid playful elements, excessive colors, or typical social media tropes. Use:

- Clean lines, generous whitespace, stark typography.
- A calm, confident layout — think transit information boards.
- Dark navy (#1a1a2e) as primary, near-white (#f5f5f7) background, white cards with subtle borders.
- Uppercase micro-labels for metadata (DEPARTURE, SEATS).
- Monospace font for contact info.
- Responsive — stacks cleanly on mobile.

### Templates to generate (in templates/tcesavari/):

- **ride_list.html** — Card grid of upcoming rides. Each card shows destination, departure time, seats, host username, and contact info. Page subtitle: "Active departures from TCE campus". Includes "+ Offer a Ride" button for logged-in users.
- **ride_form.html** — Clean form card for posting a ride. Description: "Share your auto. Split the fare."
- **my_rides.html** — Personal dashboard of user's rides with a "Remove" button (POST with confirmation) on each card.

### Update existing templates:

- **base.html** — Rebrand header, nav (Rides, Offer, My Rides links for authenticated users; Log in, Sign up for anonymous), footer. All component styles (ride cards, form cards, buttons, messages) defined here.
- **accounts/signup.html** — Use field-group class for consistent form styling. Title: "Sign up — TCE Savari".

---

## 8. Admin (apps/tcesavari/admin.py)

Register the Ride model with list_display (destination, host, departure_time, seats_available), list_filter (departure_time), and search_fields (destination, host__username).
