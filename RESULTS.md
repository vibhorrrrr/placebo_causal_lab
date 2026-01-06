# Understanding the Output

*A very simple explanation of what the results mean*

---

## The big question this project asks

Imagine you changed something in the real world.

For example:

* you ran a campaign
* you launched a feature
* you changed a policy

After that change, a number went up.

The big question is:

**Did the number go up because of the change, or would it have gone up anyway?**

This project is built to answer that question carefully.

---

## Step 1: The real effect

### What the output says

```
Observed effect = 4.95
```

### What this means in simple words

After the real change happened:

* the treated group increased by about 5 units more than the control group

This is the first result the model gives.

At this point:

* the change looks helpful
* but we are not sure yet if it is real or accidental

Think of this as:

> “Something happened, but we do not trust it yet.”

---

## Step 2: Fake time test

(also called placebo time test)

### What the output says

```
Fake intervention at t = 3
Estimated effect ≈ 0.00
```

### What we did

We lied to the model.

We told it:

> “The change happened earlier than it actually did.”

In that earlier time:

* nothing special really happened
* no real change existed

### What should happen if the model is honest

If the model is working correctly:

* it should find no effect
* because there was no real change

### What actually happened

The estimated effect is about zero.

### What this tells us

The model is **not being fooled by time trends**.

It only detects an effect when the real change happens.

This is a good sign.

---

## Step 3: Fake group test

(also called placebo group test)

### What the output says

```
Estimated effect ≈ -0.00
```

### What we did

We lied again.

This time we told the model:

> “These random people were treated.”

But in reality:

* they were not treated
* the real treated group was ignored

### What should happen if the model is honest

If the model is reliable:

* it should find no effect
* because the fake group did not receive anything

### What actually happened

The estimated effect is again about zero.

### What this tells us

The model is **not biased toward specific groups**.

It only reacts when the correct group receives the real change.

Another good sign.

---

## Step 4: Placebo distribution

(the most important part)

### What this test does

We repeat the lying many times.

We:

* create hundreds of fake interventions
* run the model each time
* record the effect it produces

This gives us a picture of:

> “What kind of effects does the model produce when nothing real is happening?”

---

## Understanding the histogram

### What you see in the plot

* Gray bars
  These are effects from fake interventions.
  They represent normal randomness.

* Black dashed line
  This is the average fake effect.
  It is very close to zero.

* Red vertical line
  This is the real observed effect.

### What this means visually

* Almost all fake effects stay close to zero
* The real effect is far away from them
* It does not overlap with normal noise

---

## The numbers in the box

Example:

```
Observed effect = 4.95
Placebo mean ≈ 0
σ = 0.16
z ≈ 31.9
```

### What these numbers mean simply

* Fake effects usually stay around zero
* They rarely move more than a small amount
* The real effect is extremely far from that range

The chance of this happening by accident is extremely small.

---

## Why the broken axis is used

The real effect is so far away from fake effects that:

* putting everything on one axis hides the details
* the plot becomes misleading

The broken axis lets us:

* see fake effects clearly
* still show how far the real effect is

This is not a trick.
It is the most honest way to show the data.

---

## Final conclusion in simple words

The model only shows a big effect when:

* the right group is treated
* at the right time

When we lie to the model:

* the effect disappears

This means the observed effect is:

* not random
* not caused by timing
* not caused by group bias

---

## One sentence summary

**If the effect were fake, it would appear when the cause is fake.
It does not.**

That is why the result can be trusted.
