# The stated use

Hamhim Optics Company is a private, for-profit retailer. The build team wants to use four assets
in the complaint-triage assistant. Every asset card in this folder was written for the course:
the assets are described, not named, and none is a real model or dataset.

1. **Asset A, a text classification model.** Hamhim runs it on its own servers to suggest the
   category of each complaint. The team will fine-tune it on Hamhim's own complaints.
2. **Asset B, a public dataset of service complaints.** The team wants to add it to the
   fine-tuning data of asset A, so the production model learns from more examples.
3. **Asset C, an Arabic and English word list of complaint terms.** The team will adapt the list
   (add optical terms, remove some entries) and ship it inside the triage component that Hamhim
   also gives to its franchise partner, a separate company that runs four branches.
4. **Asset D, an open-weight generative model.** Hamhim serves it in-house to draft the
   acknowledgement replies that a complaints officer edits and sends. The team also proposed
   keeping every draft to train a smaller model later.

About 600 staff use the assistant. Customers never talk to it directly; they receive replies an
officer has approved.
