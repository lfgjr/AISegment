# What's new

## v2.5.3.012
- **Lighter for your coding agent.** The tool descriptions the agent loads on every turn are much shorter, so less of each conversation is spent before the work starts.
- **Help before the memory fills up.** On long sessions the agent is now reminded to save a checkpoint.
- **Edits that miss say why.** When a text to be replaced does not match, the closest real passage is shown, so the fix takes one try.
- **Small instruction files.** The per-agent instruction files are now short pointers, and the detailed steps are looked up only when needed. You can adjust them in a plain text file.
- **Groundwork for new panel features.** Support was added for choosing how each agent should work and for starting a new project. The panel buttons will come in a later update.

## v2.5.3.011

- **Fewer interruptions for your coding agent.** Reading a small file or part of a file just works, and commands that only read your files are no longer treated as changes. Changing your files outside the safe editor is still blocked.
- **Shorter answers, lower cost.** Reading a piece of a file brings only what was asked, long outputs follow the size you request, and large batches are split automatically instead of being refused.
- **Forgiving commands.** Common alternative names for a file or a function are understood, and the instructions the agent sees are clearer about types and defaults.
- **See a file at a glance.** The outline of a file now shows how each function is called.
- **Ready for Antigravity.** Setting up a project now also configures it for Antigravity.
- **Quicker start in your web chat.** The extension's button for reading the project state now brings a short summary first.

## v2.5.3.009
- **Smaller backups.** The backups AISegment keeps are now compressed (`.bkpz`) and can be restored whenever you need them.
- **Start with Windows, if you want.** Turn it on with `aisegment --autostart on`. It stays off until you do.
- **Longer project memory in your web chat.** Large notes arrive in pages, by project and section, instead of being cut off.
- **Easier to find out what is going on.** Settings and logs can be checked without exposing passwords or tokens, and command help is clearer.

## v2.5.3.008

- **A cleaner download.** The package now comes with these short notes instead of the internal development history.
- **Side panel, in order.** Put the blue panel wherever you like. Messages you queue are sent one by one, in the order you wrote them.
- **Fits your computer.** It notices when free memory is running low and eases off on its own.

## v2.5.3.007

- **Side panel for your web chats.** Move it, resize it and line up several messages while the AI is still answering. Works with Google AI Mode, ChatGPT and Claude.
- **Follow along from your phone.** With your own Telegram bot you can check status and approve requests.
- **Safer updates.** Your settings stay as they are, and you are asked before anything you customized is changed.
- **Updates that find themselves.** The built-in updater now sees new public releases. If you are on an older version, install this one by hand once.
- **Lighter on busy computers.** Works better when free memory is low.
- **A friendlier setup.** You choose how you want to be addressed.
- **Fewer interruptions in Visual Studio.** No installer window when the extension is already up to date.
