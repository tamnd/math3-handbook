---
title: "Hàm cực đại Hardy-Littlewood"
source: content/N13-harmonic-analysis/01-maximal-function/index.md
source_hash: "05761cc0"
translator: agent
reviewed_by: ""
---

Lấy khối $f = 1_{[0, 1]}$ và một điểm $x$ của đường thẳng. Khoảng nào quanh $x$ có trung bình lớn nhất của $f$? Với $x = 2$, khoảng phải kéo dài tới khối, và khoảng tốt nhất có tâm $2$ là $(0, 4)$. Trung bình trên nó là $\frac14$. Nếu $x$ được phép nằm ở bất kỳ chỗ nào trong khoảng, thì $(0, 2 + \varepsilon)$ với một $\varepsilon > 0$ nhỏ tốt hơn, và trung bình trên nó gần $\frac12$ tùy ý. @fig:hmx-opening cho thấy cả hai trung bình lớn nhất với mỗi $x$.

::: figure fig:hmx-opening {fig=n13-hmx-opening width=0.95}
Khối $f = 1_{[0, 1]}$, được tô, và các trung bình lớn nhất của nó. Trái: trên các khoảng có tâm $x$. Tập mà trên đó trung bình lớn nhất lớn hơn $\alpha = \frac14$ là $(-1, 2)$, có độ dài $3$. Phải: trên mọi khoảng chứa $x$. Tập này là $(-3, 4)$, có độ dài $7$.
:::

N6 đã chứng minh hai sự kiện về trung bình lớn nhất trên các hình cầu. Nó chỉ lớn hơn $\alpha$ trên một tập có độ đo không quá $3^n \lVert f \rVert_1 / \alpha$, và với $1 < p \le \infty$ chuẩn $L^p$ của nó không quá một hằng số nhân với chuẩn của $f$. Các chứng minh của cuốn sách này cần nhiều hơn. Chúng cần các hình lập phương thay cho hình cầu, các độ đo khác, các hình chữ nhật, các hàm trọng, và sự mất mát chính xác tại $p = 1$.

## Mục tiêu

Sau chương này bạn có thể:

- đọc ra một cận yếu với hằng số $1$ từ các hình lập phương nhị phân lớn nhất có trung bình cao, và so sánh chúng với các hình cầu;
- đo một hàm bằng độ lớn của các tập mà trên đó nó lớn, và dùng không gian $L^p$ yếu;
- chứng minh định lý phủ Besicovitch, và lấy đạo hàm của một độ đo Radon theo một độ đo Radon khác;
- quyết định khi nào $Mf$ khả tích trên một hình cầu, và chứng minh một cận có trọng cho $Mf$;
- chứng minh các cận $L^p$ cho trung bình trên các hình chữ nhật, và nói chúng sai ở đâu;
- kiểm soát một tích chập bằng $Mf$, và chứng minh rằng một mở rộng Poisson có các giới hạn không tiếp tuyến;
- tính các hàm cực đại của một bảng trong thời gian tuyến tính.

## Kiến thức cần có

Từ N6 bạn cần hàm cực đại (@def:ldiff-maximal) với hai cận của nó (@thm:ldiff-maximal-inequality, @prop:ldiff-maximal-lp), và định lý Lebesgue (@thm:ldiff-lebesgue-differentiation). Bạn cũng cần công thức bánh nhiều tầng (@prop:fub-layer-cake), định lý Tonelli (@thm:fub-tonelli), bất đẳng thức Hölder (@thm:lsp-holder) và tọa độ cực (@thm:cvar-polar). Mục 1.5 dùng các độ đo Radon (@def:rmk-radon, @thm:rmk-regular) và phân tích Lebesgue (@thm:radn-lebesgue-decomposition). Mục 1.8 dùng biến đổi của hàm Gauss từ N8 (@thm:ftr-gaussian).

Như trong phần đầu sách, $|E|$ là độ đo Lebesgue của $E$, $B_r(x)$ là hình cầu mở có tâm $x$ và bán kính $r$, và $\omega_n = |B_1(0)|$. Các trung bình của $f$ là các trung bình của $|f|$, nên $f$ có thể thực hoặc phức. Một độ cao là một số $\alpha > 0$.
