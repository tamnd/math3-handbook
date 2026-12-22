---
title: "Ghi chú"
source: content/A7-commutative-algebra/08-completion-artin-rees/notes.md
source_hash: "6387544e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hensel đưa ra các số $p$-adic trong một ghi chú năm 1897, dưới dạng các khai triển theo lũy thừa của một số nguyên tố, tương tự với chuỗi lũy thừa [@hensel1897]. Năm 1938, Krull nghiên cứu các vành Noether có đúng một iđêan tối đại và đặt tên cho chúng là Stellenringe [@krull1938]. Bài báo năm 1943 của Chevalley dùng tên tiếng Anh local ring (vành địa phương). Bài báo nghiên cứu tôpô do các lũy thừa của iđêan tối đại xác định, cùng với phép đầy đủ hóa [@chevalley1943]. Cohen chứng minh định lý cấu trúc của ông cho các vành địa phương đầy đủ vào năm 1946 [@cohen1946].

Bài báo năm 1956 của Rees đưa ra các chứng minh ngắn gọn cho hai định lý của Krull, định lý giao và định lý iđêan chính [@rees1956]. Bổ đề đầu tiên của bài báo là bổ đề Artin-Rees cho iđêan, được chứng minh thông qua vành $A[It, t^{-1}]$ của @exr:acmp-rees. Bài cáo phó do Sharp viết kể lại cách Rees giải thích cái tên này. Rees đã có chứng minh của mình vào năm 1954 và gửi bài báo vào tháng 5 năm 1955. Emil Artin độc lập tìm ra cùng lập luận đó, và đã giảng về nó tại một hội nghị ở Nhật Bản. Khi Nagata được hỏi công lao nên thuộc về ai, ông trả lời rằng đó là bổ đề Artin-Rees [@sharp2016].

## Đi tiếp từ đây

Chương 9 dùng vành phân bậc liên kết và bổ đề Artin-Rees để đo độ dài của $A/\mathfrak{m}^n$ tăng như thế nào. Chương này cũng chứng minh rằng bậc của sự tăng trưởng này là chiều của vành địa phương. Chương 11 so sánh một vành địa phương chính quy với đầy đủ hóa của nó. Chương 12 suy ra từ @thm:acmp-exact và @prop:acmp-tensor rằng $\hat{A}$ phẳng trên một vành Noether $A$.

Trong Mathlib [@mathlib2026], bộ lọc là `Ideal.Filtration` và `Ideal.Filtration.Stable`, với `Ideal.stableFiltration` cho $(I^nM)$. @prop:acmp-same-topology là `Ideal.Filtration.Stable.bounded_difference`. Tôpô của một vành là `Ideal.adicTopology`. Đầy đủ hóa là `AdicCompletion`, với ánh xạ `AdicCompletion.of`. Vị từ `IsAdicComplete` kết hợp `IsHausdorff` và `IsPrecomplete`, và @prop:acmp-complete là `AdicCompletion.isAdicComplete`, cho một iđêan hữu hạn sinh. Với một vành địa phương $A$, phần 2 của @prop:acmp-local là `AdicCompletion.isLocalRing_of_fg`, cùng với `AdicCompletion.maximalIdeal_eq_map_of_fg` và `AdicCompletion.isAdicComplete_of_fg`. Đại số Rees là `reesAlgebra`, @lem:acmp-stable-finite là `Ideal.Filtration.submodule_fg_iff_stable`, và @thm:acmp-artin-rees là `Ideal.exists_pow_inf_eq_pow_smul`. @thm:acmp-exact là `AdicCompletion.map_exact`, cùng với `AdicCompletion.map_injective` và `AdicCompletion.map_surjective`. @prop:acmp-tensor là `AdicCompletion.ofTensorProduct_bijective_of_finite_of_isNoetherian`. Chuỗi lũy thừa là `PowerSeries` và `MvPowerSeries`, và @cor:acmp-power-series là `MvPowerSeries.isNoetherianRing`. Các phần của @thm:acmp-krull-intersection là `Ideal.mem_iInf_smul_pow_eq_bot_iff`, `Ideal.iInf_pow_smul_eq_bot_of_le_jacobson` và `Ideal.iInf_pow_eq_bot_of_isDomain`, cùng với `Ideal.iInf_pow_eq_bot_of_isLocalRing` cho các vành địa phương. @prop:acmp-hensel là `IsAdicComplete.henselianRing`, một thể hiện của lớp `HenselianRing`, cho các đa thức đơn khởi và không có tính duy nhất. Các số nguyên $p$-adic là `PadicInt`, với `hensels_lemma`. Chúng tôi không tìm thấy trong thư viện dạng nào của @thm:acmp-noetherian cho một vành Noether tổng quát.

## Sách khác

[@atiyahmacdonald1969, Chapter 10] đi từ các nhóm tôpô đến đầy đủ hóa, và chứng minh các định lý về tính khớp và tính Noether theo cùng thứ tự. [@eisenbud1995] trình bày vành phân bậc liên kết và bổ đề Artin-Rees trước, rồi đến đầy đủ hóa cùng bổ đề Hensel sau đó. [@matsumura1986] gộp đầy đủ hóa và bổ đề Artin-Rees vào một mục.
