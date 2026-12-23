---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/04-ramification/notes.md
source_hash: "359b4fe7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kummer đã phân tích các số nguyên tố trong $\mathbb{Q}(\zeta_p)$ trước khi có các iđêan. Ông phát hiện rằng các nhân tử của $q \neq p$ do cấp của $q$ modulo $p$ chi phối, và ông gọi các nhân tử của mình là các số nguyên tố lý tưởng [@kummer1847]. Dedekind mang điều này tới mọi trường số. Năm 1878 ông chứng minh @thm:ramk-kummer-dedekind và @thm:ramk-criterion, và ông đưa ra trường bậc ba của @prop:ramk-no-power-basis [@dedekind1878]. Năm 1882 ông đưa vào iđêan sai phân và chứng minh quan hệ của nó với biệt thức [@dedekind1882].

Năm 1894 Hilbert nghiên cứu các nguyên tố của một mở rộng Galois bằng các nhóm con của nhóm của nó [@hilbert1894a]. Các tên nhóm phân rã và nhóm quán tính được dịch từ *Zerlegungsgruppe* và *Trägheitsgruppe* của ông, và ông dùng lại chúng trong báo cáo năm 1897 [@hilbert1897]. Frobenius công bố định lý của mình về mật độ của các kiểu chu trình năm 1896 [@frobenius1896]. Chebotarev chứng minh dạng cho các lớp liên hợp [@chebotarev1926].

## Đi tiếp từ đây

Chương 5 chứng tỏ rằng một trường khác $\mathbb{Q}$ có một số nguyên tố phân nhánh. Chương 8 viết quy tắc của @prop:ramk-quadratic bằng một hàm của $p$, là đặc trưng của trường. Chương 9 dùng @thm:ramk-cyclotomic cho số học của các trường chia đường tròn, và Chương 10 biến các dạng phân rã của mọi số nguyên tố thành một tích, là hàm zeta của $K$. Câu hỏi những số nguyên tố nào phân rã hoàn toàn trong một mở rộng abel của một trường số bất kỳ là chủ đề của lý thuyết trường các lớp.

Trong Mathlib [@mathlib2026], @thm:ramk-fundamental là `Ideal.sum_ramification_inertia_eq_finrank`. Định lý của Kummer và Dedekind là `KummerDedekind.normalizedFactorsMapEquivNormalizedFactorsMinPolyMk`, và với các trường số có `NumberField.Ideal.primesOverSpanEquivMonicFactorsMod`. @thm:ramk-discriminant là `NumberField.not_dvd_discr_iff_isUnramifiedIn`, và @thm:ramk-different-norm là `NumberField.absNorm_differentIdeal`. Phương trình $efg = [L : K]$ là `Ideal.ncard_primesOver_mul_ramificationIdxIn_mul_inertiaDegIn`, và tính chất @eq:ramk-frobenius là `IsArithFrobAt`.

## Sách khác

[@marcus2018, Chapters 3 and 4] trình bày cùng chủ đề theo cùng thứ tự, với lý thuyết Galois trong một chương riêng và nhiều bài tập. [@neukirch1999, Chapter I] ngắn hơn và làm việc với các mở rộng của các miền Dedekind, và Chương III ở đó trình bày iđêan sai phân và biệt thức. [@cox2013] bắt đầu với các số nguyên tố dạng $x^2 + ny^2$ và đi từ chúng tới lý thuyết trường các lớp.
