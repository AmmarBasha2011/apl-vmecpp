"""مولّد تلقائياً — مكتبة vmecpp لـ APL.

مكتبة vmecpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vmecpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VMECPP_FUNCS = {
    "فميكب_اوتبوت_نمط": "vmecpp.OutputMode",
    "فميكب_اوتوديف_ديفيرينتيابل_فميك": "vmecpp.autodiff.DifferentiableVmec",
    "فميكب_اوتوديف_ماك_سولفير": "vmecpp.autodiff.make_solver",
    "فميكب_اوتوديف_واوت_تورويدال_فلوكس_ديريفاتيف": "vmecpp.autodiff_wout.toroidal_flux_derivative",
    "فميكب_اوتوديف_واوت_ستاتيك_فيلدس": "vmecpp.autodiff_wout.static_fields",
    "فميكب_اوتوديف_واوت_ماس_بروفيل": "vmecpp.autodiff_wout.mass_profile",
    "فميكب_اوتوديف_واوت_هالف_جريد_بروفيليس": "vmecpp.autodiff_wout.half_grid_profiles",
    "فميكب_اوتوديف_واوت_واوت_كوانتيتيس": "vmecpp.autodiff_wout.wout_quantities",
    "فميكب_ثريد_1_أول_تابل": "vmecpp.Threed1FirstTable",
    "فميكب_ثريد_1_اكسيس_جيوميتري": "vmecpp.Threed1AxisGeometry",
    "فميكب_ثريد_1_بيتاس": "vmecpp.Threed1Betas",
    "فميكب_ثريد_1_جيوميتريك_اند_ماجنيتيك_كوانتيتيس": "vmecpp.Threed1GeometricAndMagneticQuantities",
    "فميكب_ثريد_1_شافرانوف_ينتيجرالس": "vmecpp.Threed1ShafranovIntegrals",
    "فميكب_ثريد_1_فولوميتريكس": "vmecpp.Threed1Volumetrics",
    "فميكب_جكس_B_اوت": "vmecpp.JxBOut",
    "فميكب_جيوميتري_جيوميتري": "vmecpp.geometry.Geometry",
    "فميكب_جيوميتري_جيوميتري_تري_سطّح": "vmecpp.geometry.Geometry.tree_flatten",
    "فميكب_جيوميتري_جيوميتري_تري_ونفلاتين": "vmecpp.geometry.Geometry.tree_unflatten",
    "فميكب_جيوميتري_فروم_كب": "vmecpp.geometry.from_cpp",
    "فميكب_جيوميتري_ماك": "vmecpp.geometry.make",
    "فميكب_جيوميتري_يفالوات": "vmecpp.geometry.evaluate",
    "فميكب_سولفير_حالة": "vmecpp.SolverState",
    "فميكب_سيمسوبت_كومبات_فميك": "vmecpp.simsopt_compat.Vmec",
    "فميكب_سيمسوبت_كومبات_فميك_اسبيكت": "vmecpp.simsopt_compat.Vmec.aspect",
    "فميكب_سيمسوبت_كومبات_فميك_اكتب_ينبوت": "vmecpp.simsopt_compat.Vmec.write_input",
    "فميكب_سيمسوبت_كومبات_فميك_جلب_دوفس": "vmecpp.simsopt_compat.Vmec.get_dofs",
    "فميكب_سيمسوبت_كومبات_فميك_جلب_ينبوت": "vmecpp.simsopt_compat.Vmec.get_input",
    "فميكب_سيمسوبت_كومبات_فميك_حمّل_واوت_فروم_اوتفيل": "vmecpp.simsopt_compat.Vmec.load_wout_from_outfile",
    "فميكب_سيمسوبت_كومبات_فميك_ريكومبوت_بيل": "vmecpp.simsopt_compat.Vmec.recompute_bell",
    "فميكب_سيمسوبت_كومبات_فميك_شغّل": "vmecpp.simsopt_compat.Vmec.run",
    "فميكب_سيمسوبت_كومبات_فميك_ضبط_دوفس": "vmecpp.simsopt_compat.Vmec.set_dofs",
    "فميكب_سيمسوبت_كومبات_فميك_ضبط_مبول_نتور": "vmecpp.simsopt_compat.Vmec.set_mpol_ntor",
    "فميكب_سيمسوبت_كومبات_فميك_ضبط_ينداتا": "vmecpp.simsopt_compat.Vmec.set_indata",
    "فميكب_سيمسوبت_كومبات_فميك_فاكوم_ويل": "vmecpp.simsopt_compat.Vmec.vacuum_well",
    "فميكب_سيمسوبت_كومبات_فميك_فولوم": "vmecpp.simsopt_compat.Vmec.volume",
    "فميكب_سيمسوبت_كومبات_فميك_متوسط_شير": "vmecpp.simsopt_compat.Vmec.mean_shear",
    "فميكب_سيمسوبت_كومبات_فميك_متوسط_يوتا": "vmecpp.simsopt_compat.Vmec.mean_iota",
    "فميكب_سيمسوبت_كومبات_فميك_يكستيرنال_كورينت": "vmecpp.simsopt_compat.Vmec.external_current",
    "فميكب_سيمسوبت_كومبات_فميك_يوتا_اكسيس": "vmecpp.simsopt_compat.Vmec.iota_axis",
    "فميكب_سيمسوبت_كومبات_فميك_يوتا_يدج": "vmecpp.simsopt_compat.Vmec.iota_edge",
    "فميكب_شغّل": "vmecpp.run",
    "فميكب_ضبط_بروفيل": "vmecpp.set_profile",
    "فميكب_فري_باونداري_ميثود": "vmecpp.FreeBoundaryMethod",
    "فميكب_فميك_W_اوت": "vmecpp.VmecWOut",
    "فميكب_فميك_W_اوت_ساف": "vmecpp.VmecWOut.save",
    "فميكب_فميك_W_اوت_فروم_واوت_ملف": "vmecpp.VmecWOut.from_wout_file",
    "فميكب_فميك_اوتبوت": "vmecpp.VmecOutput",
    "فميكب_فميك_ينبوت": "vmecpp.VmecInput",
    "فميكب_فميك_ينبوت_إلى_جسون": "vmecpp.VmecInput.to_json",
    "فميكب_فميك_ينبوت_ريسيز": "vmecpp.VmecInput.resize",
    "فميكب_فميك_ينبوت_ريسيز_1_د_اكسيس_كويف": "vmecpp.VmecInput.resize_1d_axis_coeff",
    "فميكب_فميك_ينبوت_ريسيز_2_د_كويف": "vmecpp.VmecInput.resize_2d_coeff",
    "فميكب_فميك_ينبوت_ساف": "vmecpp.VmecInput.save",
    "فميكب_فميك_ينبوت_فروم_ملف": "vmecpp.VmecInput.from_file",
    "فميكب_فميك_ينبوت_مفاتيح": "vmecpp.VmecInput.keys",
    "فميكب_قس_كواسيسيميتري_إجمالي": "vmecpp.qs.quasisymmetry_total",
    "فميكب_قس_كواسيسيميتري_ريسيدوالس": "vmecpp.qs.quasisymmetry_residuals",
    "فميكب_قس_ماجنيتيك_فيلد_سترينجث": "vmecpp.qs.magnetic_field_strength",
    "فميكب_ميرسير": "vmecpp.Mercier",
    "فميكب_هالف_جريد_فيلدس": "vmecpp.HalfGridFields",
    "فميكب_هل_فميك_2000_ينبوت": "vmecpp.is_vmec2000_input",
    "فميكب_يتيراتيون_ستيل": "vmecpp.IterationStyle",
    "فميكب_يملك_يكساكت_فورك_جاكوبيان": "vmecpp.has_exact_force_jacobian",
    "فميكب_ينسور_فميك_2000_ينبوت": "vmecpp.ensure_vmec2000_input",
    "فميكب_ينسور_فميكب_ينبوت": "vmecpp.ensure_vmecpp_input",
}

VMECPP_CONSTS = {
    "فميكب_اوتوديف_واوت_MU_0": "vmecpp.autodiff_wout.MU_0",
    "فميكب_فري_باونداري_ميثود_BIEST": "vmecpp.FreeBoundaryMethod.BIEST",
    "فميكب_فري_باونداري_ميثود_ONLY_COILS": "vmecpp.FreeBoundaryMethod.ONLY_COILS",
    "فميكب_فري_باونداري_ميثود_نيستور": "vmecpp.FreeBoundaryMethod.NESTOR",
    "فميكب_يتيراتيون_ستيل_VMEC_8_52": "vmecpp.IterationStyle.VMEC_8_52",
    "فميكب_يتيراتيون_ستيل_بارفميك": "vmecpp.IterationStyle.PARVMEC",
}

IMPORT_MODULES = ['vmecpp', 'vmecpp.autodiff', 'vmecpp.autodiff_wout', 'vmecpp.geometry', 'vmecpp.qs', 'vmecpp.simsopt_compat']
IMPORT_CHECK = r"(?<![\w.])(?:vmecpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VMECPP_HELP = [
    "# vmecpp - مكتبة vmecpp للغة APL",
]

_VMECPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vmecpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VMECPP_CONSTS:
        return VMECPP_CONSTS[word]
    if word in VMECPP_FUNCS:
        return VMECPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VMECPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VMECPP_TOKEN.sub(_vmecpp_replace, text)
