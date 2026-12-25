---
title: "Giả thuyết Birch và Swinnerton-Dyer và định lý modula"
source: content/T4-elliptic-curves/12-bsd-modularity/index.md
source_hash: "f04a3353"
translator: agent
reviewed_by: ""
---

Khoảng năm 1960, Birch và Swinnerton-Dyer đếm số điểm của các đường cong eliptic modulo nhiều số nguyên tố trên máy tính EDSAC ở Cambridge. Họ lập tích của $N_p/p$ trên các số nguyên tố tốt không vượt quá $X$, trong đó $N_p$ là số điểm trên $\mathbb{F}_p$. Tích tăng nhanh hơn khi đường cong có nhiều điểm hữu tỉ hơn. Vẽ theo $\log\log X$, lôgarit của nó đi theo một đường thẳng có hệ số góc là hạng (@fig:bsdm-opening).

::: figure fig:bsdm-opening {fig=t4-bsdm-opening width=0.95}
Lôgarit của $\prod_{p \le X} N_p/p$, trên các số nguyên tố có rút gọn tốt, theo $\log\log X$ với 21 cận $X = 10^{k/4}$ từ $10$ đến $10^6$. Bốn đường cong có độ dẫn 11, 37, 389 và 5077 và hạng 0, 1, 2 và 3. Các đường nét đứt có hệ số góc 0, 1, 2 và 3 được vẽ qua điểm cuối cùng của mỗi đường cong.
:::

Về hình thức, tích này là giá trị tại $s = 1$ của hàm L của đường cong. Birch và Swinnerton-Dyer phỏng đoán rằng cấp của không điểm của $L(E, s)$ tại $s = 1$ bằng hạng, và họ dự đoán hệ số đầu. Giả thuyết này chưa được chứng minh trong trường hợp tổng quát, và nó là một trong các Bài toán Thiên niên kỷ của Viện Clay.

Hàm L có nghĩa tại $s = 1$ vì các đường cong eliptic trên $\mathbb{Q}$ là modula: hàm L của chúng là hàm L của các dạng cusp trọng số 2. Wiles, Taylor, Breuil, Conrad và Diamond chứng minh điều này từ năm 1995 đến năm 2001, và trường hợp nửa ổn định của nó chứng minh định lý lớn Fermat. Chương này phát biểu cả hai kết quả, kiểm tra chúng trên các đường cong có độ dẫn 11 và 37, và phác thảo chứng minh định lý lớn Fermat.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $a_p$ tại các số nguyên tố tốt và xấu, các độ dẫn nhỏ, và các tích của Birch và Swinnerton-Dyer;
- viết ra tích Euler của $L(E, s)$ và chứng minh rằng nó hội tụ khi $\operatorname{Re} s > 3/2$;
- tính $L(E, 1)$ và $L'(E, 1)$, và kiểm tra dạng mạnh trên $y^2 + y = x^3 - x$;
- định nghĩa các dạng cusp trọng số 2 cho $\Gamma_0(N)$, và ghép dạng mức 11 với một đường cong;
- giải thích đường cong Frey và định lý Ribet chứng minh định lý lớn Fermat như thế nào;
- nói rõ những trường hợp nào của giả thuyết đã được chứng minh.

## Kiến thức cần có

Từ Chương 3 bạn cần [[good-reduction|rút gọn tốt]] (@def:tors-good-reduction) và [[minimal-weierstrass-equation|các phương trình Weierstrass tối tiểu]] (@sec:tors-reduction). Từ Chương 4 bạn cần [[rank-of-elliptic-curve|hạng của đường cong eliptic]] (@def:mord-rank) và [[canonical-height|độ cao chính tắc]] (@def:mord-canonical), cùng regulator được định nghĩa ngay sau nó. Từ Chương 5 bạn cần [[selmer-group|các nhóm Selmer]] và phần 2 của [[tate-shafarevich-group|nhóm Tate-Shafarevich]] (@def:tdsc-sha). Từ Chương 6 bạn cần [[trace-of-frobenius|vết Frobenius]] $a_p$ (@def:ecff-trace) và cận Hasse (@thm:ecff-hasse). Từ Chương 8 bạn cần [[real-period|chu kỳ thực]] (@def:ctor-real-period). Chương 9 cho tác động Galois trên môđun Tate (@prop:isog-galois-gl2), và rút gọn của nó theo môđun $p$ là tác động trên $E[p]$.

Từ N5, Chương 12 bạn cần [[euler-product|tích Euler]] của $\zeta$ (@thm:gz-euler-product) và [[analytic-continuation|thác triển giải tích]]. Bạn cũng cần [[gamma-function|hàm gamma]] (@thm:gz-gamma-continuation) và phương trình hàm của $\zeta$ (@thm:gz-functional-equation). Từ N5, Chương 13 bạn cần [[modular-group|nhóm modula]] (@def:ell-modular-group) và miền cơ bản của nó (@prop:ell-fundamental-domain). Từ T1, Chương 9 bạn cần [[fermat-last-theorem|định lý lớn Fermat]] (@def:dio-flt) và trường hợp $n = 4$ của nó (@prop:dio-flt4).
