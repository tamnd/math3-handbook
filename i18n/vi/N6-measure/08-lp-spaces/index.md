---
title: "Không gian $L^p$"
source: content/N6-measure/08-lp-spaces/index.md
source_hash: "3728cd81"
translator: agent
reviewed_by: ""
---

Một hàm lớn đến mức nào? Lấy $f = 2$ trên $[0, \frac14]$ và $f = 1$ trên $(\frac14, 1]$, được vẽ trong @fig:lsp-opening. Diện tích dưới $|f|$ là $\frac54$. Diện tích dưới $f^2$ là $\frac74$, một số đo năng lượng, và căn bậc hai của nó là $\sqrt{7/4} \approx 1.32$. Chiều cao của $f$ là $2$. Mỗi số đo độ lớn của $f$ theo một cách riêng, và mỗi số cho một khoảng cách giữa hai hàm.

::: figure fig:lsp-opening {fig=n6-lsp-opening width=0.95}
Ba độ lớn của cùng một hàm $f$ trên $[0, 1]$. Trái: diện tích dưới $|f|$ là $\lVert f \rVert_1 = 1.25$. Giữa: diện tích dưới $f^2$ là $\frac74$, và $\lVert f \rVert_2 = \sqrt{7/4} \approx 1.32$. Phải: chiều cao là $\lVert f \rVert_\infty = 2$.
:::

Chương này nghiên cứu các không gian $L^p$ gồm các hàm có độ lớn hữu hạn theo từng kiểu. Độ lớn $\lVert f \rVert_p$ được định nghĩa với $1 \le p \le \infty$ (@sec:lsp-norms). Các bất đẳng thức Young, Hölder và Minkowski biến nó thành một chuẩn (@sec:lsp-holder). Với chuẩn này mỗi $L^p$ là đầy đủ (@sec:lsp-complete), và với $p < \infty$ các hàm đơn giản trù mật trong nó, còn các hàm bậc thang và các hàm liên tục trù mật trong $L^p(\mathbb{R}^n)$ (@sec:lsp-dense). Các hàm có thể hội tụ theo nhiều cách, và @sec:lsp-modes so sánh chúng. Tích chập với một cái bướu hẹp làm trơn một hàm và thay đổi nó rất ít trong $L^p$ (@sec:lsp-convolution). Không gian $L^2$ có một tích trong, và trong đó mỗi điểm có một điểm gần nhất trong một tập lồi đóng (@sec:lsp-hilbert). @sec:lsp-compact cho biết những tập nào của $L^p$ là compact, và mục cuối đọc lại chương này bằng ngôn ngữ của P1 (@sec:lsp-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- tìm các chuẩn $L^p$ của một hàm, xác định với những $p$ nào nó thuộc $L^p$, và so sánh các không gian $L^p$ với các $p$ khác nhau;
- chứng minh các bất đẳng thức Young, Hölder, Minkowski và Jensen, và dùng chúng để chặn các tích phân;
- chứng minh rằng $L^p$ đầy đủ, rằng các hàm đơn giản trù mật trong nó với $p < \infty$, và rằng các hàm bậc thang và các hàm liên tục trù mật trong $L^p(\mathbb{R}^n)$;
- phân biệt hội tụ hầu khắp nơi, hội tụ theo độ đo và hội tụ trong $L^p$, với một phản ví dụ cho mỗi kéo theo bị thiếu;
- làm trơn một hàm bằng một hàm làm trơn, và tìm điểm gần nhất của một tập lồi đóng trong $L^2$;
- kiểm tra tính compact của một tập trong $L^p(\mathbb{R}^n)$ bằng định lý của Kolmogorov và Riesz.

## Kiến thức cần có

Từ Chương 2 đến 4 bạn cần độ đo, tính chính quy và các hàm bậc thang xấp xỉ (@def:salg-measure, @thm:salg-continuity, @thm:omeas-regularity, @thm:mfn-simple-approx). Từ Chương 5 bạn cần tích phân và các quy tắc của nó (@def:lint-integrable, @prop:lint-zero-ae, @prop:lint-finite-ae, @prop:lint-markov, @prop:lint-translation). Từ Chương 6 bạn cần các định lý hội tụ (@thm:mct-monotone, @thm:mct-dominated, @prop:mct-borel-cantelli), và từ Chương 7 định lý Tonelli và tích chập (@thm:fub-tonelli, @def:fub-convolution). Từ N3 bạn cần không gian định chuẩn, tính đầy đủ và tính compact (@def:nsp-normed-space, @def:nsp-banach-space, @cor:cpt-closed-totally-bounded, @thm:asc-arzela-ascoli). Từ A1 bạn cần tích trong (@def:inner-product-space).
