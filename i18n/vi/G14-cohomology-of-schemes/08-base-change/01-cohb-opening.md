---
title: "Số chiều có thể nhảy"
source: content/G14-cohomology-of-schemes/08-base-change/01-cohb-opening.md
source_hash: "b415b88a"
translator: agent
reviewed_by: ""
---

## Các phân thớ trên một đường thẳng

Cho $k$ là một trường. Với mỗi $c \in k$, lớp $c \cdot [x_0^{-1}x_1^{-1}]$ trong $H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) = k$ ứng với một mở rộng
$$ 0 \to \mathcal{O}(-2) \to \mathcal{E}_c \to \mathcal{O} \to 0 $$ {#eq:cohb-extension}
các bó trên $\mathbb{P}^1_k$ (@prop:shfc-ext-one). Bó $\mathcal{E}_c$ là tự do địa phương hạng $2$, và ta được một họ phân thớ với tham số $c$. Bó $\mathcal{E}_c$ có bao nhiêu lát cắt?

Các nhóm $H^0(\mathcal{O}(-2))$ và $H^1(\mathcal{O})$ bằng $0$ (@thm:cpsp-cohomology). Vậy dãy khớp dài là
$$ 0 \to H^0(\mathcal{E}_c) \to k \xrightarrow{\ c\ } k \to H^1(\mathcal{E}_c) \to 0 , $$ {#eq:cohb-line-sequence}
vì cấu xạ nối gửi $1$ đến lớp của mở rộng. Với $c \neq 0$, cấu xạ nối là một đẳng cấu, và $h^0(\mathcal{E}_c) = h^1(\mathcal{E}_c) = 0$. Với $c = 0$, cấu xạ nối bằng $0$, và $h^0(\mathcal{E}_0) = h^1(\mathcal{E}_0) = 1$. Thật ra $\mathcal{E}_0 = \mathcal{O}(-2) \oplus \mathcal{O}$. Với $c \neq 0$, tổng duy nhất của hai phân thớ đường có bậc tổng cộng $-2$ và không có lát cắt khác không là $\mathcal{O}(-1) \oplus \mathcal{O}(-1)$, nên $\mathcal{E}_c$ là tổng này (@thm:cpsp-splitting). @fig:cohb-jump cho thấy hai con số.

::: figure fig:cohb-jump {fig=g14-cohb-jump width=0.8}
Các số $h^0(\mathcal{E}_c)$ và $h^1(\mathcal{E}_c)$ dọc theo đường thẳng của các tham số $c$. Cả hai bằng $0$ với $c \neq 0$, và cả hai nhảy lên $1$ tại $c = 0$. Hiệu của chúng luôn là $0$.
:::

Tại điểm đặc biệt, cả hai số nhảy lên chứ không nhảy xuống. Chúng nhảy tại cùng một điểm và với cùng một lượng, nên $\chi(\mathcal{E}_c) = h^0 - h^1$ không thay đổi. Hơn nữa, lát cắt của $\mathcal{E}_0$ không thác triển được: không có thay đổi nhỏ nào của $c$ mang lát cắt này đi theo.

## Các điểm trên một đường bậc ba

Họ thứ hai nằm trên một đường cong. Cho $k$ là đóng đại số, $E \subset \mathbb{P}^2_k$ là một đường bậc ba trơn và $O \in E$ là một điểm cố định. Với mỗi điểm $P \in E$, ta có phân thớ đường $\mathcal{O}_E(P - O)$. Các lát cắt của nó là các hàm hữu tỉ trên $E$ triệt tiêu tại $O$ và có nhiều nhất một cực điểm đơn tại $P$. Với $P = O$, bó này là $\mathcal{O}_E$, và các lát cắt của nó là các hằng số. Với $P \neq O$, không có hàm nào như thế ngoài $0$: một hàm có đúng một cực điểm đơn cho ta một đẳng cấu $E \cong \mathbb{P}^1$ (@cor:cdiv-one-pole). Nhưng $h^1(\mathcal{O}_E) = 1$ (@prop:cpsp-hypersurface) và $h^1(\mathcal{O}_{\mathbb{P}^1}) = 0$. Vậy
$$ h^0(E, \mathcal{O}_E(P - O)) = \begin{cases} 1 & \text{nếu } P = O , \\ 0 & \text{nếu } P \neq O . \end{cases} $$ {#eq:cohb-elliptic}
Hai trường hợp này được vẽ trong @fig:cohb-elliptic.

::: figure fig:cohb-elliptic {fig=g14-cohb-elliptic width=0.95}
Trái: một đường bậc ba trơn với điểm cố định $O$ và một điểm di động $P$. Phải: số $h^0(\mathcal{O}_E(P - O))$ như một hàm của $P \in E$. Số này bằng $1$ tại một điểm của đường cong và bằng $0$ tại mọi điểm khác.
:::

Đặc trưng Euler của $\mathcal{O}_E(P - O)$ bằng $0$ với mỗi $P$. Ta thấy điều này từ các dãy $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E \to \kappa(O) \to 0$ và $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E(P - O) \to \kappa(P) \to 0$. Vậy $h^1$ cũng nhảy, và nhảy theo cùng một cách.

## Các câu hỏi

Cho $f : X \to Y$ là một cấu xạ riêng và $\mathcal{F}$ là một bó mạch lạc trên $X$. Ta xem các thớ $X_y$ cùng với các bó $\mathcal{F}_y$ như một họ với tham số $y \in Y$. Có hai cách để tính đối đồng điều:

- trên mỗi thớ: các không gian vectơ $H^i(X_y, \mathcal{F}_y)$ trên các trường thặng dư $\kappa(y)$,
- cho cả họ: các bó mạch lạc $R^if_\ast\mathcal{F}$ trên $Y$ (@thm:sfin-proper).

Một lớp của cả họ có thu hẹp lên mỗi thớ. Điều này cho ta một ánh xạ
$$ R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y) . $$ {#eq:cohb-fibre-map}
Trong cả hai ví dụ, ánh xạ này không là toàn ánh với $i = 0$ tại điểm đặc biệt. Trong ví dụ thứ nhất, hãy lấy cơ sở là đường thẳng afin với tọa độ $c$. Khi đó ảnh trực tiếp bằng $0$, như ta sẽ thấy, nhưng thớ đặc biệt có một lát cắt khác không. Ta đặt ra ba câu hỏi.

1. Các số $h^i(X_y, \mathcal{F}_y)$ phụ thuộc vào $y$ như thế nào? Các Mục 8.2 và 8.3 trả lời: với một họ *phẳng*, chúng nhảy lên trên các tập con đóng, và tổng đan dấu của chúng là hằng địa phương.
2. Khi nào @eq:cohb-fibre-map là một đẳng cấu? Mục 8.4 cho ta một cách kiểm tra chỉ tại một điểm $y$.
3. Họ cho biết điều gì nếu ánh xạ này không là đẳng cấu, hoặc nếu không có tính phẳng? Mục 8.7 trả lời bằng các lân cận vô cùng bé của thớ, và Mục 8.8 rút ra các kết luận về các thớ liên thông.

Mục 8.5 áp dụng hai câu trả lời đầu cho các phân thớ đường thay đổi theo một tham số. Mục 8.6 nghiên cứu những họ nhỏ nhất, đó là các họ trên vành $k[\varepsilon]$ với $\varepsilon^2 = 0$.

::: check chk:cohb-opening

1. Thay $\mathcal{O}(-2)$ trong @eq:cohb-extension bằng $\mathcal{O}(-1)$. Có những mở rộng nào của $\mathcal{O}$ bởi $\mathcal{O}(-1)$?
2. Tìm $h^0$ và $h^1$ của $\mathcal{E}_c \otimes \mathcal{O}(1)$ với mọi $c \in k$.
3. Cho $P, Q \in E$ là hai điểm. Với những cặp nào thì $h^0(E, \mathcal{O}_E(P - Q)) \neq 0$?
:::
