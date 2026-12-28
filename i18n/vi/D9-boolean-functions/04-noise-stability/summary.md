---
title: "Tóm tắt"
source: content/D9-boolean-functions/04-noise-stability/summary.md
source_hash: "6051fab1"
translator: agent
reviewed_by: ""
---

- Trong một cặp đầu vào tương quan với hệ số $\rho$, ký hiệu $(x, y)$, các cặp tọa độ là độc lập, cả hai điểm đều có phân phối đều và $\mathbb{E}[x_i y_i] = \rho$. Một bản sao với tỉ lệ lật $\delta$ có $\rho = 1 - 2\delta$ (@def:nstb-correlated).
- Toán tử nhiễu nhân mức $k$ với $\rho^k$: $T_\rho f = \sum_S \rho^{|S|} \hat{f}(S) \chi_S$, và $T_\rho T_\sigma = T_{\rho\sigma}$ (@prop:nstb-noise-operator).
- $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f]$, và với hàm Boole $f$, $\operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f]$. Một hàm Boole công bằng $f$ có $\operatorname{Stab}_\rho[f] \le \rho$ với $\rho > 0$, và với $\rho < 1$, đẳng thức chỉ xảy ra tại $\pm x_i$ (@prop:nstb-stability).
- Sheppard: $\Pr[X \le 0, Y \le 0] = \frac{1}{4} + \frac{1}{2\pi} \arcsin \rho$ với một cặp biến chuẩn (@lem:nstb-sheppard). Vậy $\operatorname{Stab}_\rho[\mathrm{Maj}_n] \to \frac{2}{\pi} \arcsin \rho$, và mỗi trọng lượng $W^k[\mathrm{Maj}_n]$ dần tới hệ số của $\rho^k$ trong chuỗi này (@thm:nstb-majority).
- Với ba ứng viên và mô hình văn hóa vô tư, hai vectơ phiếu bất kỳ trong $x, y, z$ tạo thành một cặp đầu vào tương quan với hệ số $-\frac{1}{3}$, và $\Pr[\text{hợp lý}] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f]$ (@thm:nstb-kalai). Với hàm đa số, xác suất này dần tới $0.91226$ (@cor:nstb-guilbaud).
- Nếu các quy tắc tôn trọng các phiếu nhất trí và không bao giờ cho một vòng quẩn, thì chúng là cùng một hàm độc tài $x_i$, với ba ứng viên (@thm:nstb-arrow) và với $m \ge 3$ ứng viên (@cor:nstb-arrow-many).
- Một quy tắc cho một vòng quẩn với xác suất $\varepsilon$ có $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$, và nó trùng với dấu của phần ở mức 1 của nó, trừ trên một tập có xác suất không vượt quá $\frac{9}{2} \varepsilon$ (@prop:nstb-robust).
- Mọi hàm ngưỡng tuyến tính đều có $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2}$, với mọi số bit (@thm:nstb-peres).
- Một dãy nhạy với nhiễu khi và chỉ khi trọng lượng của nó rời khỏi mỗi tập bị chặn gồm các mức $1, \dots, k$ (@prop:nstb-sensitive). Nó ổn định với nhiễu khi và chỉ khi trọng lượng của nó ở lại trên một tập bị chặn gồm các mức, đều theo các hàm của dãy. Các hàm đa số ổn định với nhiễu; các hàm chẵn lẻ, các hàm bộ lạc và hàm đa số đệ quy nhạy với nhiễu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_\rho$ | toán tử nhiễu với hệ số tương quan $\rho$ | @sec:nstb-operator |
| $\operatorname{Stab}_\rho[f]$ | độ ổn định với nhiễu của $f$ tại hệ số tương quan $\rho$ | @sec:nstb-operator |
| $\operatorname{NS}_\delta[f]$ | độ nhạy với nhiễu của một hàm Boole $f$ tại tỉ lệ lật $\delta$ | @sec:nstb-operator |
| $\mathrm{NAE}(a, b, c)$ | hàm chỉ thị của biến cố ba dấu không đồng thời bằng nhau | @sec:nstb-condorcet |
| $W^{[1, k]}[f]$ | trọng lượng Fourier của $f$ ở các mức từ $1$ đến $k$ | @sec:nstb-sequences |
| $W^{> k}[f]$ | trọng lượng Fourier của $f$ ở các mức trên $k$ | @sec:nstb-sequences |
| $R_h$ | hàm đa số đệ quy của ba bit, với $h$ vòng trên $3^h$ bit | @sec:nstb-sequences |
