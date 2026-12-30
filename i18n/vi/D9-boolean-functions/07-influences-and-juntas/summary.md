---
title: "Tóm tắt"
source: content/D9-boolean-functions/07-influences-and-juntas/summary.md
source_hash: "8b3fdbc1"
translator: agent
reviewed_by: ""
---

- Nếu $f$ là hàm Boole, thì $D_i f$ có các giá trị $-1$, $0$, $1$, và tính siêu co cho $\sum_{S \ni i} 3^{1 - |S|} \hat{f}(S)^2 \le \operatorname{Inf}_i[f]^{3/2}$ (@lem:kkln-derivative). Dạng lấy tổng của bất đẳng thức này cho $\operatorname{MaxInf}[f] \ge 9 \, I'^{-2} \, 9^{-I'}$ với $I' = \mathbf{I}[f]/\operatorname{Var}(f)$ (@prop:kkln-edge).
- Định lý Kahn-Kalai-Linial: mỗi hàm Boole $f$ trên $n$ bit có một tọa độ với $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) \ln n / (n \ln 81)$ (@thm:kkln-kkl). Các hàm bộ lạc cho thấy cỡ $\ln n / n$ là đúng.
- Một hàm bắc cầu $f$ có $\mathbf{I}[f] \ge \operatorname{Var}(f) \ln n / \ln 81$ (@cor:kkln-transitive). Mỗi tính chất của đồ thị đóng với phép đẳng cấu đều bắc cầu trên các cạnh.
- Bất đẳng thức Talagrand đúng với mỗi hàm thực $f$: $\operatorname{Var}(f) \le \sum_i 2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$ (@thm:kkln-talagrand). Với hàm Boole $f$, các số hạng là $4 \operatorname{Inf}_i[f] / \ln(e^2/\operatorname{Inf}_i[f])$ (@eq:kkln-talagrand-boolean), và từ đó suy ra định lý Kahn-Kalai-Linial với hằng số $\frac{1}{8}$.
- Nếu $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ với một $a > 0$ nào đó, thì dãy $(f_m)$ nhạy với nhiễu. Với các hàm tăng, nếu tổng này không dần tới $0$ thì dãy không nhạy với nhiễu (@prop:kkln-noise). Định lý Benjamini-Kalai-Schramm chỉ cần tổng dần tới $0$ (@thm:kkln-bks).
- Hàm Boole tốt nhất của các bit trong $J$ là $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$, và khoảng cách của nó đến $f$ nằm giữa $\frac{1}{4} W$ và $\frac{1}{2} W$, trong đó $W$ là trọng lượng bên ngoài $J$ (@prop:kkln-best-junta).
- Định lý Friedgut: mỗi hàm Boole $f$ là $\varepsilon$-gần một junta của không quá $27^{\mathbf{I}[f]/\varepsilon}$ bit, đó là các bit có $\operatorname{Inf}_i[f] \ge \varepsilon^2 \, 9^{1 - k}/\mathbf{I}[f]^2$ với $k = \lceil \mathbf{I}[f]/\varepsilon \rceil - 1$ (@thm:kkln-friedgut).
- Hàm bộ lạc ở xa các junta nhỏ: mỗi junta $\varepsilon$-gần $\mathrm{Tribes}_{w, s_w}$ có ít nhất $(1 - 14 \varepsilon) w s_w$ bit, và có nhiều hơn $2^{\mathbf{I}[f] - 1}$ bit khi $\varepsilon \le \frac{1}{28}$ (@prop:kkln-sharp). Vậy kích thước phải tăng theo hàm mũ của $\mathbf{I}[f]$.
- Một đuôi nhỏ $W^{> k}[f] \le \varepsilon$ cho một junta của không quá $\mathbf{I}[f]^3 \, 9^{k - 1}/\varepsilon^2$ bit (@prop:kkln-tail). Một đuôi nhỏ hơn nhiều cũng cho một junta với các hàm thực có giá trị trong $[-1, 1]$ (@thm:kkln-dfko).
- Với $n$ lớn, hằng số tốt nhất trong @thm:kkln-kkl nằm giữa $\frac{1}{2}$ và $1$, và giá trị chính xác của nó chưa được biết.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x \circ \pi$ | điểm có các tọa độ $(x \circ \pi)_k = x_{\pi(k)}$ | @sec:kkln-kkl |
| $W_{\not\subseteq J}[f]$ | trọng lượng Fourier của các tập $S \not\subseteq J$ | @sec:kkln-juntas |
