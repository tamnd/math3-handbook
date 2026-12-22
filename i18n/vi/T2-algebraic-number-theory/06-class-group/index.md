---
title: "Tính hữu hạn của nhóm lớp"
source: content/T2-algebraic-number-theory/06-class-group/index.md
source_hash: "ae7c31ca"
translator: agent
reviewed_by: ""
---


Một vành các số nguyên có thể cách tính phân tích duy nhất bao xa? Chương 3 đo khoảng cách này bằng nhóm lớp $\operatorname{Cl}(K)$. Cấp của nó là $1$ khi và chỉ khi mọi iđêan của $\mathcal{O}_K$ là iđêan chính, và khi đó các phần tử chỉ phân tích theo một cách. Chương 5 tìm được một phần tử nhỏ trong mỗi iđêan. Chương này kết hợp hai kết quả đó, và chứng tỏ rằng nhóm lớp luôn hữu hạn. Cấp của nó là số lớp. @fig:fcls-opening cho thấy số này với các trường bậc hai $\mathbb{Q}(\sqrt d)$ có $\lvert d \rvert \leq 200$.

::: figure fig:fcls-opening {fig=t2-fcls-opening width=0.8}
Số lớp $h$ của $\mathbb{Q}(\sqrt d)$ với các $d$ không có nhân tử bình phương có $\lvert d \rvert \leq 200$. Các cột ở dưới trục là các trường ảo, $d < 0$, và các cột ở trên trục là các trường thực, $d > 0$. Giá trị lớn nhất là $h = 20$ tại $d = -194$. Với $d > 0$, các giá trị chỉ là $1$, $2$, $3$ và $4$.
:::

Chứng minh cho nhiều hơn một cận. Nó cho một danh sách hữu hạn các iđêan nguyên tố sinh ra nhóm lớp, và các phần tử có chuẩn nhỏ cho các quan hệ giữa chúng. Bằng phương pháp này, ta tính các nhóm lớp bằng tay, rồi biến nó thành một thuật toán với dạng chuẩn Smith. Sau đó ta dùng tính hữu hạn. Nó giải các phương trình $x^2 + d = y^3$ cho nhiều $d$ cùng một lúc. Nó làm cho mọi iđêan trở thành iđêan chính sau khi ta cho hữu hạn số nguyên tố trở thành khả nghịch, hoặc sau khi ta chuyển sang một trường lớn hơn. Một chứng minh thứ hai, của Hurwitz, hoàn toàn không dùng thể tích.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng nhóm lớp của một trường số là hữu hạn, và nói những iđêan nào đại diện cho các lớp của nó;
- tính nhóm lớp của một trường nhỏ bằng tay, với các quan hệ và với một chứng minh rằng không lớp nào bị bỏ sót;
- lập một ma trận quan hệ, đọc một nhóm từ dạng chuẩn Smith của ma trận đó, và nói một phép tìm các quan hệ chứng minh được điều gì;
- giải $x^2 + d = y^3$ khi $3$ không chia hết số lớp của $\mathbb{Q}(\sqrt{-d})$;
- biến một vành các số nguyên thành một miền iđêan chính bằng cách cho hữu hạn số nguyên tố trở thành khả nghịch;
- chứng minh tính hữu hạn lần thứ hai bằng bổ đề chia của Hurwitz, và so sánh cận của nó với cận Minkowski.

## Kiến thức cần có

Từ Chương 3, bạn cần [[ideal-class-group|nhóm lớp]] $\operatorname{Cl}(K)$, [[norm-of-ideal|chuẩn của iđêan]] và [[hermite-normal-form-ideal|dạng chuẩn Hermite của iđêan]]. Từ Chương 4, bạn cần phân tích của $p\mathcal{O}_K$ với một số nguyên tố $p$, và từ Chương 5, [[minkowski-bound|cận Minkowski]] $M_K$ của @eq:geon-mk cùng với @thm:geon-small-element. Từ A3 hoặc A4, bạn cần [[smith-normal-form|dạng chuẩn Smith]] của một ma trận nguyên (Chương 8 của A3, Chương 9 của A4). Từ A7, Chương 10, bạn cần các [[dedekind-domain|miền Dedekind]], và từ A7, Chương 2, [[ring-localization|địa phương hóa của một vành]].
