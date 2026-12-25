---
title: "Ước lượng Calderón-Zygmund và lý thuyết Lᵖ"
source: content/N11-elliptic-equations/07-lp-estimates/index.md
source_hash: "5fe896f5"
translator: agent
reviewed_by: ""
---

Từ $\Delta u$ ta thấy được bao nhiêu về $D^2 u$? Laplacian là tổng của $n$ đạo hàm cấp hai, và nó không nói gì về các đạo hàm hỗn hợp. Dù vậy, với các hàm thử, tích phân của $|D^2 u|^2$ bằng tích phân của $(\Delta u)^2$. Tổng biết mọi số hạng của nó, theo nghĩa trung bình bình phương.

Chương này đặt cùng câu hỏi cho lũy thừa bậc $p$. Câu trả lời là có khi $1 < p < \infty$ và là không ở cả hai đầu mút. Đây là một định lý của Calderón và Zygmund từ năm 1952, và nó mở ra một lĩnh vực mới. Chứng minh cần một công cụ mới: một cách tách một hàm thành một phần bị chặn và một phần chỉ lớn trên một ít hình lập phương.

::: figure fig:ecz-opening {fig=n11-ecz-opening width=0.95}
Hàm $u = xy \log r$ trên hình vuông $|x|, |y| \le 1$. (a) $\Delta u = \frac{4xy}{r^2}$, có các giá trị nằm giữa $-2$ và $2$. (b) $\partial_{12} u$, tiến tới $-\infty$ tại $0$. Các đường mức ứng với cùng các giá trị trong cả hai hình.
:::

Từ bất đẳng thức với toán tử Laplace, bằng phương pháp đóng băng hệ số của Chương 6, ta được các ước lượng cho những toán tử có hệ số liên tục. Các ước lượng này đúng với vế phải thuộc $L^p$, và vế phải này không nhất thiết bị chặn. Chúng cũng cho ta các nghiệm có các đạo hàm yếu tới cấp hai trong $L^p$ và thỏa mãn phương trình hầu khắp nơi.

Phần cuối đi tiếp xuống những giả thiết yếu hơn. Nếu các hệ số chỉ bị chặn và đo được, thì các đạo hàm cấp hai nằm ngoài tầm với. Nhưng gradient của một nghiệm yếu tốt hơn một chút so với điều mà định nghĩa nói: nó thuộc $L^p$ với một số $p > 2$. Phần thu được là nhỏ, và đó là một trong những sự kiện hữu ích nhất của lý thuyết này.

## Mục tiêu

Sau chương này bạn có thể:

- tách một hàm ở mức $t$ bằng các hình lập phương dừng, và dùng hai phần đó;
- chứng minh cận của $D^2 u$ theo $\Delta u$ trong $L^p$, và chứng tỏ rằng cận này sai với $p = 1$ và $p = \infty$;
- phát biểu các ước lượng trong $W^{2,p}$ cho các toán tử có hệ số liên tục, và nói các hằng số phụ thuộc vào những gì;
- giải $-\Delta u = f$ trong $W^{2,p}(U)$ với $f \in L^p(U)$;
- dùng một bất đẳng thức Hölder ngược để nâng một số mũ;
- tính các đạo hàm cấp hai bằng biến đổi Fourier nhanh.

## Kiến thức cần có

Từ Chương 1: các không gian $W^{k,p}(U)$ (@def:esb-sobolev-space), tính trù mật (@prop:esb-local-approximation) và vết (@thm:esb-trace-kernel). Từ Chương 2: tính compact (@thm:esm-rellich-kondrachov), bất đẳng thức nội suy cho gradient (@lem:esm-interpolation) và bất đẳng thức Sobolev-Poincaré (@cor:esm-sobolev-poincare). Từ Chương 4: bất đẳng thức Caccioppoli (@prop:edq-caccioppoli) và bài toán Dirichlet trơn (@cor:edq-classical). Từ Chương 6: đóng băng hệ số và @lem:esc-absorb. Từ N6: [[weak-type-inequality|cận yếu]] cho hàm cực đại (@thm:ldiff-maximal-inequality), bổ đề Vitali (@thm:ldiff-vitali-lemma) và công thức bánh nhiều tầng (@prop:fub-layer-cake). Từ N7: đối ngẫu của $L^p$ (@thm:refl-lp-dual). Từ N8: định lý Plancherel (@thm:plch-plancherel). Từ N9: thế vị Newton (@thm:pgn-newtonian).

Trong chương này $n \ge 2$. Với $n = 1$ chỉ có một đạo hàm cấp hai, và không có gì để chứng minh. Nhưng các bổ đề về hình lập phương cũng đúng với $n = 1$, khi đó các hình lập phương là các khoảng, và một số ví dụ dùng chúng trên đường thẳng. Ta ký hiệu $\lVert f \rVert_p$ là chuẩn trong $L^p(\mathbb{R}^n)$, $p' = \frac{p}{p-1}$ là số mũ liên hợp, và $\lVert D^2 u \rVert_p$ là chuẩn của $|D^2 u| = \big( \sum_{i,j} (\partial_{ij} u)^2 \big)^{1/2}$. Chữ $C$ chỉ các hằng số có thể thay đổi từ dòng này sang dòng khác.
