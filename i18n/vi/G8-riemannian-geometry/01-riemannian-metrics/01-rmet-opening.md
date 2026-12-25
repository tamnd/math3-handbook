---
title: "Một mặt xuyến phẳng"
source: content/G8-riemannian-geometry/01-riemannian-metrics/01-rmet-opening.md
source_hash: "2aa1622d"
translator: agent
reviewed_by: ""
---

Đặt $F(u, v) = (\cos u, \sin u, \cos v, \sin v)$. Ảnh của $F \colon \mathbb{R}^2 \to \mathbb{R}^4$ là tích của hai đường tròn đơn vị, nên nó là một mặt xuyến $T$. Các đạo hàm riêng $(-\sin u, \cos u, 0, 0)$ và $(0, 0, -\sin v, \cos v)$ là các vectơ đơn vị trực giao. Vậy mêtric mà $\mathbb{R}^4$ cảm sinh trên $T$ là $du^2 + dv^2$, và $F$ là một phép đẳng cự địa phương từ mặt phẳng lên $T$ (@eq:tlie-flat-torus). Một mảnh nhỏ của $T$ là một mảnh của mặt phẳng, bị uốn cong nhưng không bị kéo giãn. Ta nói một mêtric là phẳng nếu mỗi điểm có một lân cận đẳng cự với một tập mở của $\mathbb{R}^n$. Với các mặt, G3 gọi trường hợp này là “mặt dẹt”. Vậy $T$ là một xuyến phẳng, chính là hình vuông được dán của @fig:rmet-opening.

Mặt xuyến tròn xoay trong $\mathbb{R}^3$ với các bán kính $a > b$ có mêtric $(a + b\cos v)^2 du^2 + b^2 dv^2$ (@eq:tlie-torus-metric). Độ cong của nó $K = \frac{\cos v}{b(a + b\cos v)}$ dương trên nửa ngoài và âm trên nửa trong.

Không có mặt compact nào trong $\mathbb{R}^3$ là phẳng. Tại điểm xa gốc tọa độ nhất, một mặt như vậy có $K > 0$ (@thm:gcv-compact-elliptic). Mặt phẳng có $K = 0$, và một phép đẳng cự địa phương bảo toàn $K$ (@thm:egr-theorema-egregium).

Do đó cuốn sách này không bắt đầu từ các mặt trong không gian. Đối tượng là một đa tạp $M$ với một tích trong trên mỗi không gian tiếp xúc, và một mặt trong $\mathbb{R}^3$ là một trường hợp riêng. Theo một định lý của Nash, mỗi đa tạp Riemann đẳng cự với một đa tạp con của một $\mathbb{R}^N$ nào đó (xem phần ghi chú), nhưng ta không dùng điều này.

::: example ex:rmet-flat-lengths (Cùng một đường cong trên hai mặt xuyến)
Đặt $\gamma(t) = (t, 2t + 1)$ với $0 \le t \le 2\pi$, trong các tọa độ $(u, v)$. Đây là một đường cong khép kín trên cả hai mặt xuyến, chính là đường xiên của @fig:rmet-opening. Trên xuyến phẳng, tốc độ của nó là $\sqrt5$, nên độ dài của nó là $2\pi\sqrt5 = 14.0496$. Trên mặt xuyến tròn xoay với $a = 2$ và $b = 0.8$, tốc độ của nó là $\sqrt{(2 + 0.8\cos v)^2 + 2.56}$ với $v = 2t + 1$. Một phép tính tổng bằng số cho độ dài $16.2517$.
:::

@prop:rmet-flat-tori quyết định khi nào hai xuyến phẳng đẳng cự với nhau. Chương 4 chứng minh rằng mặt cầu $S^2$ không có mêtric phẳng nào.

::: check chk:rmet-opening
1. Đường cong $t \mapsto F(t, 0)$, $0 \le t \le 2\pi$, trên xuyến phẳng có độ dài bằng bao nhiêu?
2. Mặt trụ $x^2 + y^2 = 1$ trong $\mathbb{R}^3$ có phẳng không? Vì sao điều này không mâu thuẫn với lập luận về điểm xa nhất?
:::
