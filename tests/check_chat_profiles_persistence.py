#!/usr/bin/env python3
"""Static regression checks for 0.14 chat profiles and persistence."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
cpp = (ROOT / "src/assistantpopup.cpp").read_text(encoding="utf-8")
h = (ROOT / "src/assistantpopup.h").read_text(encoding="utf-8")
cmake = (ROOT / "CMakeLists.txt").read_text(encoding="utf-8")
checks = {
    "four selectable personalities are available": all(x in cpp for x in ('QStringLiteral("gemma")', 'QStringLiteral("lucifer")', 'QStringLiteral("ashley")', 'QStringLiteral("bitch")')),
    "personality prompt bootstraps are distinct": all(x in cpp for x in ('You are LUCIFER', 'You are ASHLEY', 'You are BITCH', 'You are GEMMA')),
    "user name is included in the system profile": 'Preferred name: %1' in cpp,
    "personality selection is persisted": 'profile/personality' in cpp,
    "assistant transcript labels use active personality": 'displaySpeaker = active' in cpp,
    "all assistant personas retain Listen controls": 'displaySpeaker == QStringLiteral("LUCIFER")' in cpp and 'lamer-speak://' in cpp,
    "Save Chat and Load Chat actions are present": 'QStringLiteral("Save Chat")' in cpp and 'QStringLiteral("Load Chat")' in cpp,
    "conversation file has a versioned format": 'lamer-ai-chat' in cpp and 'QStringLiteral("version"), 1' in cpp,
    "conversation messages are serialized": 'QStringLiteral("conversation"), messages' in cpp,
    "Listen reply text and IDs are serialized": 'QStringLiteral("speechReplies"), replies' in cpp and 'QStringLiteral("speechReplyOrder"), replyOrder' in cpp,
    "Story Mode queue and text cache are serialized": 'QStringLiteral("storyReplyQueue"), storyQueue' in cpp and 'QStringLiteral("storyReplyTextCache"), storyCache' in cpp,
    "transcript and Listen controls are restored": 'chatView_->setHtml(html)' in cpp and 'speechReplyTexts_ = restoredReplies' in cpp,
    "profile name is restored": 'QSettings().setValue(QStringLiteral("userProfile/name"), restoredName)' in cpp,
    "bundled llama.cpp is enabled by default": 'option(LAMER_AI_BUNDLE_LLAMA' in cmake and 'FetchContent_MakeAvailable(llama_cpp)' in cmake,
    "bundled server is installed with the application": 'install(TARGETS llama-server RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})' in cmake,
    "application searches beside its executable for server": 'appDir + QStringLiteral("/llama-server")' in cpp,
}
for label, passed in checks.items():
    if not passed:
        raise SystemExit(f"FAIL {label}")
    print(f"PASS {label}")
print("All 0.14 profile and persistence checks passed.")
