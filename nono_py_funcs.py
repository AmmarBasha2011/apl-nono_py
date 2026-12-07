"""مولّد تلقائياً — مكتبة nono_py لـ APL.

مكتبة nono_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nono_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NONO_PY_FUNCS = {
    "نونو_بي_اوديت_ابروفال_جرانتيد": "nono_py.audit.approval_granted",
    "نونو_بي_اوديت_ابروفال_دينيد": "nono_py.audit.approval_denied",
    "نونو_بي_اوديت_ابروفال_مهلة": "nono_py.audit.approval_timeout",
    "نونو_بي_اوديت_اكتب_اوديت_اتيستاتيون": "nono_py.audit.write_audit_attestation",
    "نونو_بي_اوديت_الفا_ريكوردير": "nono_py.audit.AlphaRecorder",
    "نونو_بي_اوديت_الفا_ريكوردير_اكتب": "nono_py.audit.AlphaRecorder.write",
    "نونو_بي_اوديت_الفا_ريكوردير_ريكورد": "nono_py.audit.AlphaRecorder.record",
    "نونو_بي_اوديت_اوديت_اتيستاتيون_سوماري_قاموس": "nono_py.audit.AuditAttestationSummaryDict",
    "نونو_بي_اوديت_اوديت_اتيستاتيون_فيريفيكاتيون_نتيجة_قاموس": "nono_py.audit.AuditAttestationVerificationResultDict",
    "نونو_بي_اوديت_اوديت_بروف_نود_قاموس": "nono_py.audit.AuditProofNodeDict",
    "نونو_بي_اوديت_اوديت_فيريفيكاتيون_نتيجة_قاموس": "nono_py.audit.AuditVerificationResultDict",
    "نونو_بي_اوديت_اوديت_يفينت_ريكورد": "nono_py.audit.AuditEventRecord",
    "نونو_بي_اوديت_اوديت_يفينت_ريكورد_إلى_وير": "nono_py.audit.AuditEventRecord.to_wire",
    "نونو_بي_اوديت_اوديت_ينتري_بيلود": "nono_py.audit.AuditEntryPayload",
    "نونو_بي_اوديت_اوديت_ينكلوسيون_بروف_قاموس": "nono_py.audit.AuditInclusionProofDict",
    "نونو_بي_اوديت_بويلد_ليدجير_ريكورد": "nono_py.audit.build_ledger_record",
    "نونو_بي_اوديت_بويلد_ينكلوسيون_بروف": "nono_py.audit.build_inclusion_proof",
    "نونو_بي_اوديت_تكرار_سيسيون": "nono_py.audit.iter_session",
    "نونو_بي_اوديت_تكرار_ليدجير": "nono_py.audit.iter_ledger",
    "نونو_بي_اوديت_دس_باي": "nono_py.audit.dsse_pae",
    "نونو_بي_اوديت_ذيل_سيسيون": "nono_py.audit.tail_session",
    "نونو_بي_اوديت_سكروب_بوليسي_ديف_بيلود": "nono_py.audit.ScrubPolicyDiffPayload",
    "نونو_بي_اوديت_سكروب_بوليسي_ديف_بيلود_إلى_وير": "nono_py.audit.ScrubPolicyDiffPayload.to_wire",
    "نونو_بي_اوديت_سيجن_اوديت_اتيستاتيون_بوندل": "nono_py.audit.sign_audit_attestation_bundle",
    "نونو_بي_اوديت_سيسيون_ستارتيد": "nono_py.audit.session_started",
    "نونو_بي_اوديت_سيسيون_ستارتيد_يفينت": "nono_py.audit.SessionStartedEvent",
    "نونو_بي_اوديت_سيسيون_ستارتيد_يفينت_إلى_وير": "nono_py.audit.SessionStartedEvent.to_wire",
    "نونو_بي_اوديت_سيسيون_ينديد": "nono_py.audit.session_ended",
    "نونو_بي_اوديت_سيسيون_ينديد_يفينت": "nono_py.audit.SessionEndedEvent",
    "نونو_بي_اوديت_فاليدات_ليدجير_سيسيون_يد": "nono_py.audit.validate_ledger_session_id",
    "نونو_بي_اوديت_فيريفي_اوديت_اتيستاتيون": "nono_py.audit.verify_audit_attestation",
    "نونو_بي_اوديت_فيريفي_اوديت_اتيستاتيون_بوندل": "nono_py.audit.verify_audit_attestation_bundle",
    "نونو_بي_اوديت_فيريفي_سجل": "nono_py.audit.verify_log",
    "نونو_بي_اوديت_فيريفي_سيسيون_ين_ليدجير": "nono_py.audit.verify_session_in_ledger",
    "نونو_بي_اوديت_فيريفي_ينكلوسيون_بروف": "nono_py.audit.verify_inclusion_proof",
    "نونو_بي_اوديت_فيريفيكاتيون_خطأ": "nono_py.audit.VerificationError",
    "نونو_بي_اوديت_كابابيليتي_ديسيسيون": "nono_py.audit.capability_decision",
    "نونو_بي_اوديت_كابابيليتي_ديسيسيون_يفينت": "nono_py.audit.CapabilityDecisionEvent",
    "نونو_بي_اوديت_كابابيليتي_ريكويست_بيلود": "nono_py.audit.CapabilityRequestPayload",
    "نونو_بي_اوديت_كومبوت_سيسيون_ديجيست": "nono_py.audit.compute_session_digest",
    "نونو_بي_اوديت_ليدجير_ريكورد_قاموس": "nono_py.audit.LedgerRecordDict",
    "نونو_بي_اوديت_ليدجير_فيريفيكاتيون_نتيجة_قاموس": "nono_py.audit.LedgerVerificationResultDict",
    "نونو_بي_اوديت_نيتورك": "nono_py.audit.network",
    "نونو_بي_اوديت_نيتورك_اوديت_يفينت_بيلود": "nono_py.audit.NetworkAuditEventPayload",
    "نونو_بي_اوديت_نيتورك_اوديت_يفينت_بيلود_إلى_وير": "nono_py.audit.NetworkAuditEventPayload.to_wire",
    "نونو_بي_اوديت_نيتورك_يفينت": "nono_py.audit.NetworkEvent",
    "نونو_بي_اوديت_نيتورك_يفينت_إلى_وير": "nono_py.audit.NetworkEvent.to_wire",
    "نونو_بي_اوديت_ورل_افتح": "nono_py.audit.url_open",
    "نونو_بي_اوديت_ورل_افتح_ريكويست_بيلود": "nono_py.audit.UrlOpenRequestPayload",
    "نونو_بي_اوديت_ورل_افتح_يفينت": "nono_py.audit.UrlOpenEvent",
    "نونو_بي_ليميتيد_بويلد_ارجف": "nono_py.limited.build_argv",
    "نونو_بي_ليميتيد_جد_نونو_بيناري": "nono_py.limited.find_nono_binary",
    "نونو_بي_ليميتيد_شغّل": "nono_py.limited.run",
    "نونو_بي_ليميتيد_شغّل_نتيجة": "nono_py.limited.RunResult",
    "نونو_بي_ليميتيد_كابس_إلى_أعلام": "nono_py.limited.caps_to_flags",
}

NONO_PY_CONSTS = {
    "نونو_بي_اوديت_AUDIT_اتيستاتيون_بوندل_فيلينام": "nono_py.audit.AUDIT_ATTESTATION_BUNDLE_FILENAME",
    "نونو_بي_اوديت_AUDIT_اتيستاتيون_محمول_TYPE_ALPHA": "nono_py.audit.AUDIT_ATTESTATION_PREDICATE_TYPE_ALPHA",
    "نونو_بي_اوديت_AUDIT_ليدجير_فيلينام": "nono_py.audit.AUDIT_LEDGER_FILENAME",
    "نونو_بي_اوديت_AUDIT_يفينتس_فيلينام": "nono_py.audit.AUDIT_EVENTS_FILENAME",
    "نونو_بي_اوديت_CHAIN_دومين_ALPHA": "nono_py.audit.CHAIN_DOMAIN_ALPHA",
    "نونو_بي_اوديت_EVENT_دومين_ALPHA": "nono_py.audit.EVENT_DOMAIN_ALPHA",
    "نونو_بي_اوديت_HASH_الجوريثم_ALPHA": "nono_py.audit.HASH_ALGORITHM_ALPHA",
    "نونو_بي_اوديت_IN_TOTO_بيلود_TYPE": "nono_py.audit.IN_TOTO_PAYLOAD_TYPE",
    "نونو_بي_اوديت_IN_TOTO_ستاتيمينت_TYPE": "nono_py.audit.IN_TOTO_STATEMENT_TYPE",
    "نونو_بي_اوديت_سيسيون_ديجيست_دومين_ALPHA": "nono_py.audit.SESSION_DIGEST_DOMAIN_ALPHA",
    "نونو_بي_اوديت_ليدجير_CHAIN_دومين_ALPHA": "nono_py.audit.LEDGER_CHAIN_DOMAIN_ALPHA",
    "نونو_بي_اوديت_ميركل_دومين_ALPHA": "nono_py.audit.MERKLE_DOMAIN_ALPHA",
    "نونو_بي_اوديت_ميركل_ستشيم_ALPHA": "nono_py.audit.MERKLE_SCHEME_ALPHA",
    "نونو_بي_ليميتيد_OOM_EXIT_CODE": "nono_py.limited.OOM_EXIT_CODE",
}

IMPORT_MODULES = ['nono_py', 'nono_py.audit', 'nono_py.limited']
IMPORT_CHECK = r"(?<![\w.])(?:nono_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NONO_PY_HELP = [
    "# nono_py - مكتبة nono_py للغة APL",
]

_NONO_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nono_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NONO_PY_CONSTS:
        return NONO_PY_CONSTS[word]
    if word in NONO_PY_FUNCS:
        return NONO_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NONO_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NONO_PY_TOKEN.sub(_nono_py_replace, text)
