Last updated: 2026-12-08

# مكتبة vmecpp للغة APL

مكتبة vmecpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vmecpp`.

## التثبيت

```
عمار مكتبة تحميل vmecpp
```

أو من داخل مشروعك:

```apl
استورد vmecpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vmecpp`، فلازم تكون متسطبة:

```
pip install vmecpp
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 65، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فميكب_اوتبوت_نمط` | `vmecpp.OutputMode` | دالة |
| `فميكب_اوتوديف_ديفيرينتيابل_فميك` | `vmecpp.autodiff.DifferentiableVmec` | دالة |
| `فميكب_اوتوديف_ماك_سولفير` | `vmecpp.autodiff.make_solver` | دالة |
| `فميكب_اوتوديف_واوت_تورويدال_فلوكس_ديريفاتيف` | `vmecpp.autodiff_wout.toroidal_flux_derivative` | دالة |
| `فميكب_اوتوديف_واوت_ستاتيك_فيلدس` | `vmecpp.autodiff_wout.static_fields` | دالة |
| `فميكب_اوتوديف_واوت_ماس_بروفيل` | `vmecpp.autodiff_wout.mass_profile` | دالة |
| `فميكب_اوتوديف_واوت_هالف_جريد_بروفيليس` | `vmecpp.autodiff_wout.half_grid_profiles` | دالة |
| `فميكب_اوتوديف_واوت_واوت_كوانتيتيس` | `vmecpp.autodiff_wout.wout_quantities` | دالة |
| `فميكب_ثريد_1_أول_تابل` | `vmecpp.Threed1FirstTable` | دالة |
| `فميكب_ثريد_1_اكسيس_جيوميتري` | `vmecpp.Threed1AxisGeometry` | دالة |
| `فميكب_ثريد_1_بيتاس` | `vmecpp.Threed1Betas` | دالة |
| `فميكب_ثريد_1_جيوميتريك_اند_ماجنيتيك_كوانتيتيس` | `vmecpp.Threed1GeometricAndMagneticQuantities` | دالة |
| `فميكب_ثريد_1_شافرانوف_ينتيجرالس` | `vmecpp.Threed1ShafranovIntegrals` | دالة |
| `فميكب_ثريد_1_فولوميتريكس` | `vmecpp.Threed1Volumetrics` | دالة |
| `فميكب_جكس_B_اوت` | `vmecpp.JxBOut` | دالة |
| `فميكب_جيوميتري_جيوميتري` | `vmecpp.geometry.Geometry` | دالة |
| `فميكب_جيوميتري_جيوميتري_تري_سطّح` | `vmecpp.geometry.Geometry.tree_flatten` | دالة |
| `فميكب_جيوميتري_جيوميتري_تري_ونفلاتين` | `vmecpp.geometry.Geometry.tree_unflatten` | دالة |
| `فميكب_جيوميتري_فروم_كب` | `vmecpp.geometry.from_cpp` | دالة |
| `فميكب_جيوميتري_ماك` | `vmecpp.geometry.make` | دالة |
| `فميكب_جيوميتري_يفالوات` | `vmecpp.geometry.evaluate` | دالة |
| `فميكب_سولفير_حالة` | `vmecpp.SolverState` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك` | `vmecpp.simsopt_compat.Vmec` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_اسبيكت` | `vmecpp.simsopt_compat.Vmec.aspect` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_اكتب_ينبوت` | `vmecpp.simsopt_compat.Vmec.write_input` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_جلب_دوفس` | `vmecpp.simsopt_compat.Vmec.get_dofs` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_جلب_ينبوت` | `vmecpp.simsopt_compat.Vmec.get_input` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_حمّل_واوت_فروم_اوتفيل` | `vmecpp.simsopt_compat.Vmec.load_wout_from_outfile` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_ريكومبوت_بيل` | `vmecpp.simsopt_compat.Vmec.recompute_bell` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_شغّل` | `vmecpp.simsopt_compat.Vmec.run` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_ضبط_دوفس` | `vmecpp.simsopt_compat.Vmec.set_dofs` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_ضبط_مبول_نتور` | `vmecpp.simsopt_compat.Vmec.set_mpol_ntor` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_ضبط_ينداتا` | `vmecpp.simsopt_compat.Vmec.set_indata` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_فاكوم_ويل` | `vmecpp.simsopt_compat.Vmec.vacuum_well` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_فولوم` | `vmecpp.simsopt_compat.Vmec.volume` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_متوسط_شير` | `vmecpp.simsopt_compat.Vmec.mean_shear` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_متوسط_يوتا` | `vmecpp.simsopt_compat.Vmec.mean_iota` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_يكستيرنال_كورينت` | `vmecpp.simsopt_compat.Vmec.external_current` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_يوتا_اكسيس` | `vmecpp.simsopt_compat.Vmec.iota_axis` | دالة |
| `فميكب_سيمسوبت_كومبات_فميك_يوتا_يدج` | `vmecpp.simsopt_compat.Vmec.iota_edge` | دالة |
| `فميكب_شغّل` | `vmecpp.run` | دالة |
| `فميكب_ضبط_بروفيل` | `vmecpp.set_profile` | دالة |
| `فميكب_فري_باونداري_ميثود` | `vmecpp.FreeBoundaryMethod` | دالة |
| `فميكب_فميك_W_اوت` | `vmecpp.VmecWOut` | دالة |
| `فميكب_فميك_W_اوت_ساف` | `vmecpp.VmecWOut.save` | دالة |
| `فميكب_فميك_W_اوت_فروم_واوت_ملف` | `vmecpp.VmecWOut.from_wout_file` | دالة |
| `فميكب_فميك_اوتبوت` | `vmecpp.VmecOutput` | دالة |
| `فميكب_فميك_ينبوت` | `vmecpp.VmecInput` | دالة |
| `فميكب_فميك_ينبوت_إلى_جسون` | `vmecpp.VmecInput.to_json` | دالة |
| `فميكب_فميك_ينبوت_ريسيز` | `vmecpp.VmecInput.resize` | دالة |
| `فميكب_فميك_ينبوت_ريسيز_1_د_اكسيس_كويف` | `vmecpp.VmecInput.resize_1d_axis_coeff` | دالة |
| `فميكب_فميك_ينبوت_ريسيز_2_د_كويف` | `vmecpp.VmecInput.resize_2d_coeff` | دالة |
| `فميكب_فميك_ينبوت_ساف` | `vmecpp.VmecInput.save` | دالة |
| `فميكب_فميك_ينبوت_فروم_ملف` | `vmecpp.VmecInput.from_file` | دالة |
| `فميكب_فميك_ينبوت_مفاتيح` | `vmecpp.VmecInput.keys` | دالة |
| `فميكب_قس_كواسيسيميتري_إجمالي` | `vmecpp.qs.quasisymmetry_total` | دالة |
| `فميكب_قس_كواسيسيميتري_ريسيدوالس` | `vmecpp.qs.quasisymmetry_residuals` | دالة |
| `فميكب_قس_ماجنيتيك_فيلد_سترينجث` | `vmecpp.qs.magnetic_field_strength` | دالة |
| `فميكب_ميرسير` | `vmecpp.Mercier` | دالة |
| `فميكب_هالف_جريد_فيلدس` | `vmecpp.HalfGridFields` | دالة |
| `فميكب_هل_فميك_2000_ينبوت` | `vmecpp.is_vmec2000_input` | دالة |
| `فميكب_يتيراتيون_ستيل` | `vmecpp.IterationStyle` | دالة |
| `فميكب_يملك_يكساكت_فورك_جاكوبيان` | `vmecpp.has_exact_force_jacobian` | دالة |
| `فميكب_ينسور_فميك_2000_ينبوت` | `vmecpp.ensure_vmec2000_input` | دالة |
| `فميكب_ينسور_فميكب_ينبوت` | `vmecpp.ensure_vmecpp_input` | دالة |
| `فميكب_اوتوديف_واوت_MU_0` | `vmecpp.autodiff_wout.MU_0` | ثابت |
| `فميكب_فري_باونداري_ميثود_BIEST` | `vmecpp.FreeBoundaryMethod.BIEST` | ثابت |
| `فميكب_فري_باونداري_ميثود_ONLY_COILS` | `vmecpp.FreeBoundaryMethod.ONLY_COILS` | ثابت |
| `فميكب_فري_باونداري_ميثود_نيستور` | `vmecpp.FreeBoundaryMethod.NESTOR` | ثابت |
| `فميكب_يتيراتيون_ستيل_VMEC_8_52` | `vmecpp.IterationStyle.VMEC_8_52` | ثابت |
| `فميكب_يتيراتيون_ستيل_بارفميك` | `vmecpp.IterationStyle.PARVMEC` | ثابت |
