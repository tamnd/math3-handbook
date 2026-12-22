---
title: "Toán tử không bị chặn, toán tử đóng và toán tử đóng hóa được"
source: content/N12-spectral-theory/01-unbounded-operators/index.md
source_hash: "a763f739"
translator: agent
reviewed_by: ""
---

Trong cơ học lượng tử, vị trí $Q$ và động lượng $P$ của một hạt trên đường thẳng thỏa $PQ - QP = -iI$. Các toán tử bị chặn không làm được điều này. Nếu làm được, thì $P Q^n - Q^n P = -in Q^{n-1}$ với mọi $n$, và chuẩn của vế trái không quá $2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert$. Vậy $n$ sẽ ở dưới $2 \lVert P \rVert \lVert Q \rVert$ với mọi $n$ (@fig:ubd-opening).

::: figure fig:ubd-opening {fig=n12-ubd-opening width=0.95}
Các bản cắt cụt $P_m$ và $Q_m$ của động lượng và vị trí xuống $m$ hàm Hermite đầu tiên thỏa $P_m Q_m - Q_m P_m = -iI$, trừ ở một góc. Các chấm cho thấy $\lVert P_m Q_m^n - Q_m^n P_m \rVert / \lVert Q_m^{n-1} \rVert$ với $m = 10$ và $20$, mà hệ thức sẽ buộc phải bằng $n$. Chúng ở dưới $2 \lVert P_m \rVert \lVert Q_m \rVert$, các đường đứt nét: $23.6$ với $m = 10$ và $58.0$ với $m = 20$.
:::

Lối ra là từ bỏ tính bị chặn. Các toán tử của vật lý tác động trên một không gian con trù mật, tức miền xác định của chúng, và miền này là một phần của toán tử. Chương này xây dựng ngôn ngữ của các toán tử có miền xác định, các toán tử đóng và đóng hóa được, lõi và phổ, có thể rỗng hoặc là toàn bộ $\mathbb{C}$.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng $PQ - QP = -iI$ không có nghiệm là các toán tử bị chặn, và nói vì sao các toán tử của vật lý có miền xác định;
- làm việc với một toán tử như một cặp gồm một miền xác định và một ánh xạ tuyến tính, và tìm miền xác định của tổng, tích và nghịch đảo;
- quyết định một toán tử có đóng hay đóng hóa được không, và tính bao đóng của nó;
- chỉ ra rằng một không gian con là một lõi, như $C_c^\infty(\mathbb{R}^n)$ đối với $-\Delta$ trên $H^2(\mathbb{R}^n)$;
- tìm phổ và giải thức của các đạo hàm với điều kiện biên và của các toán tử nhân;
- tính các trị riêng và chuẩn của giải thức của các ma trận sai phân, và nói chúng cho biết gì và không cho biết gì về toán tử.

## Kiến thức cần có

Từ N7 bạn cần các toán tử đóng (@def:omap-closed-operator), định lý đồ thị đóng và định lý toán tử ngược bị chặn (@thm:omap-closed-graph, @thm:omap-bounded-inverse), định lý Hellinger-Toeplitz (@thm:omap-hellinger-toeplitz) và toán tử Volterra (@def:bop-volterra). Bạn cũng cần phổ của một toán tử bị chặn (@def:sptr-spectrum, @def:sptr-parts, @def:sptr-approximate, @prop:sptr-resolvent-identity, @thm:sptr-closed-bounded) và phổ của một toán tử nhân (@def:bop-multiplication, @cor:gelf-multiplication). Từ N6 bạn cần $L^2$ và các lớp hàm trù mật của nó (@thm:lsp-riesz-fischer, @thm:lsp-dense), hội tụ bị trội (@thm:mct-dominated) và các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). Từ N8 bạn cần @prop:ftr-schwartz-dense, định lý Plancherel (@thm:plch-plancherel), các không gian Sobolev (@def:tdis-sobolev, @prop:tdis-sobolev-integer) và $-\Delta$ như một toán tử nhân tử (@prop:fpde-laplacian-multiplier).

$\mathcal{H}$ là một không gian Hilbert phức với tích trong $\langle x, y \rangle$, tuyến tính theo $y$ và tuyến tính liên hợp theo $x$. Trên $L^2$, tích trong là $\langle f, g \rangle = \int \overline{f} g$.
