---
title: Mở rộng chia đường tròn
source: content/A5-galois-theory/07-cyclotomic/index.md
source_hash: "037a6bda"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}(\zeta_n)$, sinh bởi $\zeta_n = e^{2\pi i/n}$, là họ thứ hai, sau các trường hữu hạn, mà trên đó ta có thể áp dụng định lý cơ bản bằng tay. Nhóm Galois của nó là nhóm các phần tử khả nghịch modulo $n$. Vì vậy ta có thể liệt kê mọi nhóm con, và tìm mọi trường con dưới dạng một tổng các căn của đơn vị trên một lớp kề.

Với $n = 7$, nhóm là cyclic cấp 6, và nó có một nhóm con cấp 2 và một nhóm con cấp 3. Nhóm con $\{1, -1\}$ ghép mỗi căn với liên hợp phức của nó, và tổng của các cặp là các số $2\cos(2\pi k/7)$. Nhóm con $\{1, 2, 4\}$ chia sáu căn thành hai bộ ba, và tổng của các bộ ba là $(-1 \pm \sqrt{-7})/2$ (@fig:cycl-opening).

::: figure fig:cycl-opening {fig=a5-cycl-opening width=0.95}
Sáu căn nguyên thủy bậc bảy của đơn vị $\zeta^k$, $\zeta = e^{2\pi i/7}$, được nhóm theo hai cách. Trái: các bộ ba $\{\zeta, \zeta^2, \zeta^4\}$ và $\{\zeta^3, \zeta^5, \zeta^6\}$, có các tổng $(-1 \pm \sqrt{-7})/2$ sinh ra $\mathbb{Q}(\sqrt{-7})$. Phải: các cặp $\{\zeta^k, \zeta^{-k}\}$, có các tổng $2\cos(2\pi k/7)$ sinh ra trường bậc ba $\mathbb{Q}(\cos(2\pi/7))$.
:::

Trước hết, chương này dựng đa thức chia đường tròn $\Phi_n$, đa thức tối tiểu của $\zeta_n$, và chứng minh rằng nó bất khả quy trên $\mathbb{Q}$ với mọi $n$. Chứng minh rút gọn modulo nhiều số nguyên tố cùng lúc và dùng ánh xạ Frobenius. Khi đó nhóm Galois là $(\mathbb{Z}/n\mathbb{Z})^\times$, và các tổng trên các lớp kề, tức là các chu kỳ Gauss, sinh ra các trường con.

Ba kết quả cổ điển suy ra từ đó. Các chu kỳ của Gauss với $p = 17$ cho một tháp gồm bốn bước bậc hai, và do đó cho một cách dựng đa giác đều 17 cạnh. Đa giác đều $n$ cạnh dựng được đúng khi $\varphi(n)$ là một lũy thừa của 2. Và mọi trường bậc hai đều nằm trong một trường chia đường tròn. Định lý Kronecker và Weber, được phát biểu ở đây, nói điều tương tự cho mọi trường có nhóm Galois abel. Hai mục cuối rút gọn $\Phi_n$ modulo một số nguyên tố và nối chương này với luật thuận nghịch bậc hai.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm các căn của đơn vị trong một trường, và nhận ra các căn nguyên thủy;
- tính $\Phi_n$ từ $x^n - 1 = \prod_{d \mid n} \Phi_d$, và giải thích vì sao các hệ số của nó là số nguyên;
- chứng minh rằng $\Phi_n$ bất khả quy trên $\mathbb{Q}$, nên $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$;
- đồng nhất $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q})$ với $(\mathbb{Z}/n\mathbb{Z})^\times$, và vẽ các dàn nhóm con và dàn trường con với $n$ nhỏ;
- tìm một trường con của $\mathbb{Q}(\zeta_p)$ từ các chu kỳ Gauss, và giải ra $\cos(2\pi/17)$ bằng các căn bậc hai;
- quyết định những đa giác đều nào dựng được;
- tìm trường con bậc hai của $\mathbb{Q}(\zeta_p)$, và đặt một trường bậc hai vào trong một trường chia đường tròn;
- dự đoán cách $\Phi_n$ phân tích modulo một số nguyên tố $q$, và chứng minh rằng có vô hạn số nguyên tố $q \equiv 1 \pmod n$.

## Kiến thức cần có

Từ Chương 6, bạn cần [[galois-group|nhóm Galois]], [[galois-extension|các mở rộng Galois]] (@thm:ftgt-galois-equiv) và định lý cơ bản (@thm:ftgt-fundamental). Từ Chương 5, bạn cần [[frobenius-automorphism|tự đẳng cấu Frobenius]] và các liên hợp của một phần tử của một trường hữu hạn (@prop:ffld-conjugates). Từ Chương 3, bạn cần [[constructible-number|các số dựng được]] và [[fermat-prime|các số nguyên tố Fermat]] (@thm:rcc-polygon-necessary). Từ A4, bạn cần [[gauss-lemma|bổ đề Gauss]] (@prop:pring-irreducible-over-fraction-field), [[frobenius-map|ánh xạ Frobenius]] và phép rút gọn một đa thức modulo một số nguyên tố (@thm:irrt-mod-p). Từ Chương 4, bạn cần phép thử bằng đạo hàm cho nghiệm bội (@thm:sepn-multiple-root). Từ A3, bạn cần hàm Euler $\varphi$ (@def:euler-phi), [[group-of-units|nhóm các phần tử khả nghịch]] $U(n)$ (@def:grp-units-mod-n), [[cyclic-group|các nhóm cyclic]] và sự kiện mọi nhóm con hữu hạn của $F^\times$ đều cyclic (@prop:fab-field-cyclic).
