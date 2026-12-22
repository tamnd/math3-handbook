---
title: "Ghi chú"
source: content/A7-commutative-algebra/12-flatness/notes.md
source_hash: "2efa9a8c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1956 của Serre định nghĩa các môđun phẳng. Mục đích là so sánh các vành địa phương của một đa tạp đại số trên $\mathbb{C}$ với các vành chuỗi lũy thừa hội tụ [@serre1956]. Ông kiểm tra tính phẳng trên các iđêan. Trong một phụ lục, ông chứng minh rằng một vành địa phương Noether và đầy đủ hóa của nó tạo thành cái mà ông gọi là một cặp phẳng, tức là đồng cấu phẳng trung thành theo cách gọi ở đây. Bộ sách *Éléments de géométrie algébrique* của Grothendieck xét tính phẳng cho các môđun và cho các ánh xạ giữa các lược đồ. Tiêu chuẩn địa phương của @exr:flt-local-criterion nằm trong chương mở đầu của phần thứ ba [@grothendieck1961, Chapter 0, Section 10.2]. Phần thứ tư có tính đi xuống cho các cấu xạ phẳng và công thức chiều [@grothendieck1965, Section 2.3 and Section 6.1]. Bài báo năm 1969 của Lazard chứng minh rằng các môđun phẳng là các giới hạn thuận của các môđun tự do hữu hạn sinh [@lazard1969].

## Đi tiếp từ đây

Tập A10 về đại số đồng điều định nghĩa các môđun $\operatorname{Tor}$, đo xem một môđun còn cách tính phẳng bao xa. Các lược đồ trong G13 dùng các đồng cấu phẳng và phẳng trung thành, tính đi xuống và @thm:flt-hilbert-polynomial.

Trong Mathlib [@mathlib2026], một môđun phẳng là `Module.Flat`, và một đồng cấu vành phẳng là `RingHom.Flat`. Các môđun tự do và các môđun xạ ảnh là phẳng theo `Module.Flat.of_free` và `Module.Flat.of_projective`. @thm:flt-ideal-criterion là `Module.Flat.iff_rTensor_injective` cho các iđêan hữu hạn sinh, `Module.Flat.iff_rTensor_injective'` cho mọi iđêan và `Module.Flat.iff_lTensor_injective` cho phía bên kia. Bước đi qua môđun đặc trưng là `Module.Flat.iff_characterModule_baer`, hoặc `Module.Flat.iff_characterModule_injective`. @prop:flt-dedekind là `IsDedekindDomain.flat_iff_torsion_eq_bot`, và @prop:flt-pid suy ra từ `Module.Flat.flat_iff_torsion_eq_bot_of_isBezout`. Một hệ thức tầm thường là `Module.IsTrivialRelation`, và @thm:flt-equational là `Module.Flat.iff_forall_isTrivialRelation`. Phần 2 của @exr:flt-equational là `Module.Flat.exists_factorization_of_finitePresentation`. @prop:flt-local là `Module.flat_of_isLocalized_maximal`, cùng với `Module.Flat.of_isLocalizedModule`, và một địa phương hóa là phẳng theo `IsLocalization.flat`. @thm:flt-local-free là `Module.free_of_flat_of_isLocalRing`, cho các môđun hữu hạn sinh như ở đây. Trong @prop:flt-projective, `Module.Flat.projective_of_finitePresentation` đi từ phẳng đến xạ ảnh, và `Module.projective_of_localization_maximal` đi từ các iđêan tối đại đến $A$. @prop:flt-base-change là `Module.Flat.baseChange` và `Module.Flat.trans`.

Một môđun phẳng trung thành là `Module.FaithfullyFlat`, với các phép thử `Module.FaithfullyFlat.iff_flat_and_proper_ideal`, `Module.FaithfullyFlat.iff_flat_and_rTensor_faithful` và `Module.FaithfullyFlat.lTensor_reflects_exact`. @thm:flt-faithful là `PrimeSpectrum.comap_surjective_of_faithfullyFlat` cùng với mệnh đề đảo `Module.FaithfullyFlat.of_comap_surjective`. @cor:flt-local-faithful là `Module.FaithfullyFlat.of_flat_of_isLocalHom`, và @eq:flt-contract là `Ideal.comap_map_eq_self_of_faithfullyFlat`. @thm:flt-going-down là `Algebra.HasGoingDown.of_flat`. Công thức chiều dưới dạng @eq:flt-height, cho mọi đồng cấu có tính đi xuống, là `Ideal.height_eq_height_add_of_liesOver_of_hasGoingDown`. Phần 1 của @prop:flt-completion là `AdicCompletion.flat_of_isNoetherian`.

## Sách khác

Chương thứ hai của [@matsumura1980] viết về tính phẳng. [@matsumura1986] có một chương “Flatness revisited”. Tiêu chuẩn địa phương cũng có trong chương “Flat Families” của [@eisenbud1995]. Về hình học, [@mumford1999, Section III.10] viết về các cấu xạ phẳng và các cấu xạ trơn, và [@hartshorne1977, Section III.9] viết về các cấu xạ phẳng, cùng với @thm:flt-hilbert-polynomial.
