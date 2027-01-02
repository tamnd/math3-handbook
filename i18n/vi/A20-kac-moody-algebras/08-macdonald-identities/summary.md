---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/08-macdonald-identities/summary.md
source_hash: "40ae7b0b"
translator: agent
reviewed_by: ""
---

- Tích Euler $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$ chỉ có các hệ số $0$ và $\pm 1$, và lập phương của nó có các số lẻ tại các số tam giác (@eq:macd-euler-expansion, @eq:macd-cube-expansion).
- Đồng nhất thức mẫu thức của $\widehat{\mathfrak{sl}}_2$ là tích ba Jacobi theo hai biến (@thm:macd-triple). Các điểm $\rho - w\rho$ là các điểm $E(j) = (T_j, T_{j-1})$, và $w \mapsto j$ là một song ánh từ nhóm nhị diện vô hạn lên $\mathbb{Z}$.
- Các phép thế không có số hạng hằng là các đồng cấu vành giữ nguyên tích vô hạn (@lem:macd-substitution). Chúng cho định lý số ngũ giác Euler (@cor:macd-euler), hai đồng nhất thức của Jacobi (@cor:macd-jacobi) và chuỗi theta của Gauss (@cor:macd-gauss). Đồng nhất thức cho $\varphi^3$ cần một phép chia cho $1 - v$ trước khi đặt $v = 1$.
- Với mọi $\dot{\mathfrak{g}}$ đơn, đồng nhất thức mẫu thức của $X_\ell^{(1)}$ trở thành đồng nhất thức Macdonald @eq:macd-identity (@thm:macd-identity). Tổng của nó chạy trên dàn $M$, ảnh của dàn đối nghiệm (@lem:macd-lattice), và mỗi số hạng bằng $0$ hoặc bằng $\pm$ một đặc trưng bất khả quy của $\dot{\mathfrak{g}}$ (@lem:macd-chi).
- Với $e^\alpha = 1$, đồng nhất thức Macdonald cho $\varphi^{\dim \dot{\mathfrak{g}}}$ dưới dạng một tổng các số chiều có dấu $d(h^\vee\beta)$ (@thm:macd-eta). Với $\mathfrak{sl}_3$, đây là $\varphi^8$, và các hệ số của $q^{4k+3}$ trong nó bằng $0$ (@eq:macd-phi8).
- Công thức lạ $|\dot\rho|^2 = h^\vee \dim \dot{\mathfrak{g}}/12$ (@thm:macd-strange) suy ra từ đồng nhất thức mẫu thức của $\dot{\mathfrak{g}}$, toán tử Laplace và vết $\sum_{\alpha > 0}(\alpha \mid \lambda)^2 = h^\vee|\lambda|^2$ (@lem:macd-trace). Nhờ công thức này, các số mũ của $\eta^{\dim \dot{\mathfrak{g}}}$ là các bình phương độ dài (@cor:macd-eta-function).
- Ma trận xoắn $A_2^{(2)}$ cho đồng nhất thức tích năm (@prop:macd-quintuple). Sự chuyên biệt hóa chính ở mức $3$ cho các vế tích của các đẳng thức Rogers-Ramanujan (@prop:macd-level-three).
- Tích ba và định lý số ngũ giác cũng có các chứng minh bằng phân hoạch, và các hàm của chương này là các hàm theta và các dạng modula.
- Macdonald chứng minh các đồng nhất thức cho mọi hệ nghiệm afin, Dyson đã tìm ra nhiều đồng nhất thức trong số đó, và công thức của Dyson cho $\tau(n)$ là trường hợp $\mathfrak{sl}_5$ (@eq:macd-dyson). Lepowsky và Wilson chứng minh các vế tổng của Rogers và Ramanujan bằng các môđun ở mức $3$.
- Chương trình `examples/A20/macdonald` tính cả hai vế của mỗi đồng nhất thức của chương này dưới dạng các chuỗi cắt cụt.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi(q)$ | tích Euler, tích của các nhân tử $1 - q^n$ với $n \ge 1$ | @sec:macd-opening |
| $T_j$ | số $j(j + 1)/2$, với một số nguyên $j$ | @sec:macd-triple |
| $q$ | phần tử $e^{-\delta}$ của các đồng nhất thức afin, và ở những chỗ khác là biến của các chuỗi | @sec:macd-affine |
| $M$ | dàn sinh bởi các nghiệm dài của $\dot{\mathfrak{g}}$, ảnh của dàn đối nghiệm | @sec:macd-affine |
| $J(\nu)$ | tổng đan dấu của các $\varepsilon(\dot w) e^{\dot w\nu}$ trên $\dot W$ | @sec:macd-affine |
| $\dot\chi(\lambda)$ | thương $J(\lambda + \dot\rho)/J(\dot\rho)$, bằng không hoặc bằng cộng hay trừ một đặc trưng bất khả quy | @sec:macd-affine |
| $n(\beta)$ | số mũ $(\dot\rho \mid \beta) + \frac{h^\vee}{2}\lvert\beta\rvert^2$ của số hạng ứng với $\beta \in M$ | @sec:macd-affine |
| $d(\lambda)$ | số chiều có dấu, tích của các $(\lambda + \dot\rho \mid \alpha)/(\dot\rho \mid \alpha)$ trên $\alpha > 0$ | @sec:macd-eta |
| $P$ | tích của các dạng tuyến tính $(\alpha \mid \lambda)$ trên các nghiệm dương, một đa thức điều hòa | @sec:macd-strange |
| $\eta(q)$ | chuỗi $q^{1/24}\varphi(q)$, hàm eta Dedekind | @sec:macd-strange |
| $G(q)$, $H(q)$ | hai tích của các đẳng thức Rogers-Ramanujan, từ $2\Lambda_0 + \Lambda_1$ và $3\Lambda_0$ | @sec:macd-more |
| $\tau(n)$ | hàm Ramanujan, hệ số của $q^n$ trong $\eta(q)^{24}$ | @sec:macd-next |
