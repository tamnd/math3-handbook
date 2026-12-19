---
title: Ghi chú
source: content/A6-modules/07-injective-flat/notes.md
source_hash: "c5901d15"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1923, Prüfer nghiên cứu các $p$-nhóm abel, và đặt câu hỏi khi nào một nhóm đếm được trong số đó là tổng trực tiếp của các nhóm cyclic [@prufer1923]. Các nhóm $\mathbb{Z}(p^\infty)$ của @def:injf-prufer-group xuất hiện trong công trình này và mang tên ông. Năm 1940, Baer chứng minh rằng các nhóm abel là hạng tử trực tiếp của mỗi nhóm chứa chúng chính là các nhóm chia được [@baer1940]. Trong cùng bài báo, ông chứng minh tiêu chuẩn của @thm:injf-baer cho môđun trên một vành bất kỳ, và chỉ ra rằng mỗi môđun nằm trong một môđun nội xạ. Chứng minh của ông dùng quy nạp siêu hạn, còn chứng minh ngắn hơn của @thm:injf-enough-injectives bằng các đặc trưng xuất hiện muộn hơn. Năm 1953, Eckmann và Schopf chứng minh rằng mỗi môđun nằm trong một môđun nội xạ nhỏ nhất, là bao nội xạ của nó (@exr:injf-eckmannschopf1953) [@eckmannschopf1953].

Serre định nghĩa môđun phẳng năm 1956 [@serre1956]. Ông dùng chúng để so sánh các vành địa phương của một đa tạp đại số trên $\mathbb{C}$ với các vành chuỗi lũy thừa hội tụ tại các điểm của nó. Các vành các thương của một vành là phẳng trên vành đó, theo @prop:injf-localization-exact, và các vành chuỗi lũy thừa này cũng vậy. Cùng năm đó, Cartan và Eilenberg xây dựng đại số đồng điều trên nền các môđun xạ ảnh và nội xạ [@cartaneilenberg1956]. Năm 1964, Lambek chứng minh tiêu chuẩn môđun đặc trưng của @prop:injf-lambek trên một vành bất kỳ [@lambek1964]. Chứng minh của Baer rằng $\mathbb{Z}^{\mathbb{N}}$ không tự do [@baer1937] cho một nhóm phẳng không xạ ảnh, mà không cần đến mẫu số.

## Đi tiếp từ đây

A7 xây dựng đại số giao hoán trên phép địa phương hóa của @sec:injf-localization: các vành địa phương $R_{\mathfrak{p}}$, giá của một môđun, và các tính chất địa phương của @sec:injf-local. Chương 9 đặt tên cho các vành chỉ có một iđêan tối đại, như $\mathbb{Z}_{(p)}$, và nghiên cứu chúng. A10 dùng @thm:injf-enough-injectives để dựng các giải thức nội xạ, và từ đó dựng các nhóm $\operatorname{Ext}$. Các nhóm $\operatorname{Tor}$ đo mức độ $- \otimes N$ không khớp, và chúng triệt tiêu khi $N$ phẳng.

Trong Mathlib [@mathlib2026], `Module.Injective` là @def:injf-injective. `Module.Baer` là điều kiện của @thm:injf-baer, và `Module.Baer.injective` cùng `Module.Baer.of_injective` cho định lý này. `Module.Baer.of_divisible` là trường hợp $R = \mathbb{Z}$ của phần 2 của @thm:injf-pid-divisible, và `AddCommGrpCat.injective_of_divisible` là trường hợp các nhóm abel. `DivisibleBy` là @def:injf-divisible. `Module.Flat` là @def:injf-flat. `Module.Flat.iff_rTensor_injective` kiểm tra tính phẳng trên các iđêan hữu hạn sinh, và `Module.Flat.of_projective` cùng `Module.Flat.of_free` là @prop:injf-projective-flat. `Module.Flat.iff_characterModule_injective` là @prop:injf-lambek. `Module.Flat.flat_iff_torsion_eq_bot_of_isBezout` cho @thm:injf-flat-torsion-free, vì một miền iđêan chính là một miền Bézout. `LocalizedModule` và `IsLocalizedModule` là @def:injf-localized-module. `LocalizedModule.equivTensorProduct` là @thm:injf-localization-tensor, và `IsLocalization.flat` là phần 2 của @prop:injf-localization-exact. `injective_of_localized_maximal`, `surjective_of_localized_maximal` và `Module.subsingleton_of_localization_maximal` cho @thm:injf-local-global, và `Module.flat_of_localized_maximal` nói rằng tính phẳng là một tính chất địa phương.

## Sách khác

[@lam1999, Sections 3 and 4] trình bày môđun nội xạ và môđun phẳng trên một vành bất kỳ, cùng với bao nội xạ và môđun đặc trưng. [@rotman1995, Chapter 10] chứng minh định lý cấu trúc của các nhóm chia được và nhiều kết quả khác về các nhóm abel không hữu hạn sinh. [@dummitfoote2004, Section 10.5] trình bày tiêu chuẩn Baer, các nhóm chia được và môđun phẳng, với nhiều ví dụ trên $\mathbb{Z}$. [@lang2002, Chapter II] trình bày phép địa phương hóa của vành và môđun.
