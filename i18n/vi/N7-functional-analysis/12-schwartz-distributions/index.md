---
title: "Không gian lồi địa phương và phân bố"
source: content/N7-functional-analysis/12-schwartz-distributions/index.md
source_hash: "4a1d3320"
translator: agent
reviewed_by: ""
---

Hàm $f(x) = \frac12 |x|$ có một điểm gãy tại $0$. Đạo hàm của nó là $-\frac12$ ở bên trái $0$ và $\frac12$ ở bên phải, còn đạo hàm cấp hai bằng $0$ tại mỗi điểm $x \ne 0$. Hãy làm trơn điểm gãy này, chẳng hạn bằng $f_\varepsilon(x) = \frac12 \sqrt{x^2 + \varepsilon^2}$. Khi đó $f_\varepsilon''$ là một bướu hẹp gần $0$, và tích phân của nó là $f_\varepsilon'(\infty) - f_\varepsilon'(-\infty) = 1$ với mỗi $\varepsilon$. @fig:lcvx-opening cho thấy ba hàm này.

::: figure fig:lcvx-opening {fig=n7-lcvx-opening width=0.95}
Trái: $f(x) = \frac12 |x|$ và bản làm trơn $f_\varepsilon$ của nó với $\varepsilon = 0.3$. Giữa: các đạo hàm, một bước nhảy từ $-\frac12$ lên $\frac12$ và một đoạn dốc trơn. Phải: $f_\varepsilon''$ với $\varepsilon = 0.3$ và $0.1$. Mỗi bướu có diện tích $1$, và nó hẹp hơn, cao hơn khi $\varepsilon$ giảm.
:::

Khi $\varepsilon \to 0$, các bướu không có giới hạn theo nghĩa hàm số. Tác dụng của chúng lên một hàm trơn $\varphi$ thì có giới hạn: $\int f_\varepsilon'' \varphi \, dx \to \varphi(0)$. Vậy đạo hàm cấp hai của $f$ nên là ánh xạ $\varphi \mapsto \varphi(0)$. Một phân bố là một phiếm hàm tuyến tính liên tục trên các hàm thử trơn, và mỗi phân bố có đạo hàm mọi cấp.

Không gian các hàm thử không có chuẩn nào cho sự hội tụ của nó. Vì vậy, trước hết chương này nghiên cứu các không gian có tôpô sinh bởi một họ nửa chuẩn.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một ánh xạ tuyến tính giữa các không gian lồi địa phương có liên tục hay không, bằng một bất đẳng thức giữa các nửa chuẩn;
- chứng tỏ rằng một không gian với một họ đếm được các nửa chuẩn là một không gian mêtric, và nhận ra các không gian Fréchet;
- dựng các hàm thử và các hàm làm trơn, và xấp xỉ các hàm bằng các hàm trơn có giá compact;
- lấy đạo hàm của một phân bố, tính đạo hàm của các hàm có bước nhảy và có điểm gãy, và tìm giới hạn của các phân bố;
- tính nghiệm cơ bản của toán tử Laplace trong mặt phẳng và trong không gian, và giải $\Delta u = f$;
- nói vì sao không gian các hàm thử không có chuẩn nào cho sự hội tụ của nó.

## Kiến thức cần có

Từ cuốn sách này bạn cần các Chương 1 đến 5, trên hết là định lý Hahn-Banach cùng phép tách (@thm:hahn-complex, @lem:hahn-point-open) và định lý ánh xạ mở (@thm:omap-open-mapping). Một ví dụ dùng tôpô yếu và tôpô yếu-sao của Chương 7 (@def:wtop-weak, @def:wtop-weak-star), và một bài tập dùng đối ngẫu của $L^1$ của Chương 6 (@thm:refl-l1-dual). Từ N6 bạn cần sự hội tụ bị trội (@thm:mct-dominated, @thm:mct-parameter-derivative), các hàm làm trơn (@prop:lsp-mollify) và các độ đo Radon (@def:rmk-radon). Từ N2 bạn cần các đa chỉ số cùng công thức Taylor (@thm:taylor-higher-order-rn), và các định lý Green và Gauss (@thm:green-general, @thm:gauss-general). Từ N3 bạn cần định lý phạm trù Baire (@thm:baire-category), và từ G1 cần tôpô hội tụ compact (@def:fsp-compact-convergence). Mục 12.8 dùng N5.

Các vô hướng là số phức. $\Omega$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $|x|$ là chuẩn Euclid. Với một đa chỉ số $\alpha = (\alpha_1, \dots, \alpha_n)$, $|\alpha| = \alpha_1 + \dots + \alpha_n$, $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$, $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ và $\alpha! = \alpha_1! \cdots \alpha_n!$, như trong N2. Một phân bố được viết là $u$, một hàm thử là $\varphi$, $\chi$ hoặc $\theta$, một toán tử vi phân là $L$, và một nghiệm cơ bản là $E$.
