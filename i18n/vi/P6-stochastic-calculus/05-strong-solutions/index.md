---
title: Nghiệm mạnh của phương trình vi phân ngẫu nhiên
source: content/P6-stochastic-calculus/05-strong-solutions/index.md
source_hash: "d86dc8e8"
translator: agent
reviewed_by: ""
---

Một phương trình vi phân thường $x' = b(x)$ cho biết một trạng thái chuyển động thế nào. Một phương trình vi phân ngẫu nhiên thêm vào một nhiễu mà độ lớn có thể phụ thuộc vào trạng thái: $dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t$. Chương này hỏi khi nào một phương trình như vậy có nghiệm duy nhất. @fig:ssde-gbm cho thấy hai mươi nghiệm của phương trình giá cổ phiếu trong @ex:ssde-stock.

::: figure fig:ssde-gbm {fig=p6-ssde-gbm width=0.95}
Hai mươi quỹ đạo của chuyển động Brown hình học với $\mu = 0.05$, $\sigma = 0.2$ và $S_0 = 100$ trên $[0, 10]$ (nét mảnh), trung bình $100 e^{0.05 t}$ (nét liền) và trung vị $100 e^{0.03 t}$ (nét đứt). Tại $t = 10$, trung bình là $164.87$ và trung vị là $134.99$.
:::

Với các hệ số Lipschitz, câu trả lời là định lý Itô (Mục 5.3). Nghiệm liên tục theo điểm xuất phát và thời gian (Mục 5.4), và có tính Markov (Mục 5.5). Các phương trình tuyến tính được giải bằng công thức đóng (Mục 5.6). Các Mục 5.7 và 5.8 nới lỏng các điều kiện về độ tăng trưởng và độ trơn của các hệ số. Mục 5.9 chứng minh rằng lược đồ Euler-Maruyama có bậc mạnh $\frac12$.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định nghĩa của nghiệm mạnh và của tính duy nhất theo quỹ đạo;
- chứng minh sự tồn tại và tính duy nhất với các hệ số Lipschitz bằng phép lặp Picard và bổ đề Grönwall;
- xây dựng một luồng các nghiệm và chứng minh tính Markov;
- giải các phương trình tuyến tính;
- loại trừ sự bùng nổ bằng một hàm Lyapunov;
- chứng minh tính duy nhất theo quỹ đạo cho phương trình Cox-Ingersoll-Ross;
- mô phỏng một phương trình và đo bậc của lược đồ.

## Kiến thức cần có

Từ Chương 2: tích phân theo một semimartingale (@def:itoi-semimartingale-integral) dưới điều kiện @eq:itoi-local-condition, phép đẳng cự Itô (@cor:itoi-isometry), các quy tắc của @prop:itoi-stopping, các tổng trái (@prop:itoi-riemann), và tích phân Wiener (@prop:itoi-wiener-gaussian) cùng với @ex:itoi-ou và @ex:itoi-bridge. Từ Chương 3: công thức Itô (@thm:itof-ito, @cor:itof-time), quy tắc tích (@thm:itof-product) và hàm mũ ngẫu nhiên (@thm:itof-exponential). Từ Chương 4: bất đẳng thức Burkholder-Davis-Gundy (@thm:bdg-bdg). Từ P3: luật số lớn (@prop:brown-lln). Từ P4: thời điểm chạm (@prop:ctm-hitting-times), bất đẳng thức Doob (@prop:ctm-doob), định lý Kolmogorov-Chentsov trên hình lập phương (@thm:bmc-chentsov-fields), và các quá trình Gauss của @def:gpr-ou và @def:gpr-bridge. Từ N6: định lý π-λ (@thm:salg-pi-lambda) và định lý hội tụ bị trội (@thm:mct-dominated).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $B = (B^1, \dots, B^m)$ là một chuyển động Brown trong $\mathbb{R}^m$ đối với $(\mathcal{F}_t)$ (@def:bmc-brownian-rd), nên $\langle B^j, B^k \rangle_t = \delta_{jk} t$. Với một ma trận $s$ cỡ $d \times m$, ta đặt $\lvert s \rvert = (\sum_{i, j} s_{ij}^2)^{1/2}$, và $\lvert x \rvert$ là chuẩn Euclid của $x \in \mathbb{R}^d$.
