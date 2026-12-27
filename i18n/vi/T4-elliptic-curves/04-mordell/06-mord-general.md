---
title: Trường hợp tổng quát và Weil
source: content/T4-elliptic-curves/04-mordell/06-mord-general.md
source_hash: "cc5160b4"
translator: agent
reviewed_by: ""
---

Nếu $f(x) = x^3 + ax^2 + bx + c$ không có nghiệm hữu tỉ, thì $E(\mathbb{Q})$ không có điểm cấp 2, và các ánh xạ của @sec:mord-weak không được định nghĩa trên $\mathbb{Q}$. Cách thông thường để thoát ra là mở rộng trường cho đến khi các nghiệm xuất hiện.

## Chuyển sang trường của các nghiệm

Cho $E$ là @eq:mord-integral, cho $e_1, e_2, e_3$ là các nghiệm của $f$ trong $\mathbb{C}$, và cho $K = \mathbb{Q}(e_1, e_2, e_3)$. Đây là trường phân rã của $f$, một mở rộng Galois của $\mathbb{Q}$ có bậc không quá 6, với nhóm $G$. Trên $K$, các điểm có cấp chia hết 2 là $O$ và ba điểm $(e_i, 0)$, nên $E(K)$ chứa tất cả chúng. Viết $E[2]$ cho nhóm bốn điểm này.

Nhóm $G$ tác động lên $E(K)$ qua các tọa độ, với $\sigma(O) = O$. Các công thức cộng của @prop:glaw-formulas có hệ số hữu tỉ, nên $\sigma(P + Q) = \sigma(P) + \sigma(Q)$. Một điểm cố định dưới toàn bộ $G$ có tọa độ trong trường cố định của $G$, tức là $\mathbb{Q}$.

::: lemma lem:mord-kernel (Hạt nhân của phép chuyển sang K)
Phép bao hàm $E(\mathbb{Q}) \to E(K)$ cảm sinh một đồng cấu $E(\mathbb{Q})/2E(\mathbb{Q}) \to E(K)/2E(K)$. Hạt nhân của nó có nhiều nhất $4^{[K : \mathbb{Q}]} \leq 4^6$ phần tử.
:::

::: proof
Hạt nhân gồm các lớp của các điểm $P \in E(\mathbb{Q})$ với $P = 2Q_P$ cho một $Q_P \in E(K)$ nào đó. Chọn một điểm $P$ như vậy trong mỗi lớp của hạt nhân, và một $Q_P$ cho mỗi điểm. Với $\sigma \in G$,
$$ 2\sigma(Q_P) = \sigma(2Q_P) = \sigma(P) = P = 2Q_P , $$
nên $\sigma(Q_P) - Q_P$ thuộc $E[2]$. Điều này cho một hàm $c_P : G \to E[2]$, $\sigma \mapsto \sigma(Q_P) - Q_P$.

Giả sử $c_P = c_{P'}$ với hai điểm đã chọn. Khi đó $R = Q_P - Q_{P'}$ thỏa $\sigma(R) = R$ với mọi $\sigma \in G$, nên $R \in E(\mathbb{Q})$. Do đó $P - P' = 2R$ thuộc $2E(\mathbb{Q})$, và hai lớp trùng nhau. Vậy các lớp của hạt nhân nhúng đơn ánh vào tập các hàm $G \to E[2]$, tập này có $4^{|G|}$ phần tử.
:::

Hàm $c_P$ đóng vai trò của căn của đơn vị $\sigma(\alpha)/\alpha$ trong lý thuyết Kummer của A5 (@thm:kumm-pure): một nửa của một điểm hữu tỉ thay đổi dưới $\sigma$ một điểm có cấp chia hết 2.

Nửa còn lại của lập luận là tính hữu hạn của $E(K)/2E(K)$. Trên $K$, đường cong là $y^2 = (x - e_1)(x - e_2)(x - e_3)$, và ánh xạ
$$ P \mapsto (x - e_1, x - e_2) \in (K^\times/K^{\times 2})^2 $$
tổng quát hóa $\alpha$. Khi được định nghĩa thích hợp tại các điểm cấp 2, nó đơn ánh trên $E(K)/2E(K)$. Ảnh của nó nằm trong các lớp có định giá chẵn tại mọi iđêan nguyên tố của $K$ không chia hết $2\Delta$. Nhóm con đó hữu hạn vì nhóm lớp của $K$ hữu hạn và nhóm đơn vị của nó hữu hạn sinh. Tập sách này không chứng minh hai sự kiện đó của lý thuyết số đại số. T2 chứng minh cả hai (@thm:fcls-finite, @thm:unth-dirichlet). Về toàn bộ lập luận, xem [@silverman2009, Section VIII.1 and Proposition X.1.4], và về ánh xạ trên $\mathbb{Q}$, xem Chương 5.

Thừa nhận điều này, $E(\mathbb{Q})/2E(\mathbb{Q})$ ánh xạ vào một nhóm hữu hạn với hạt nhân hữu hạn, nên nó hữu hạn. Điều này hoàn tất chứng minh định lý Mordell: định lý xuống thang áp dụng được với độ cao ngây thơ của mô hình @eq:mord-integral, như trong @sec:mord-weak. Chứng minh là trọn vẹn trong tập sách này với các đường cong có một điểm hữu tỉ cấp 2, và trong các trường hợp khác nó dựa vào tính hữu hạn trên $K$ được trích dẫn.

## Định lý Weil

André Weil mở rộng định lý Mordell trong luận án năm 1929 của ông. Ông thay $\mathbb{Q}$ bằng một trường số bất kỳ, và thay đường cong eliptic bằng đa tạp Jacobi của một đường cong có giống bất kỳ.

::: theorem thm:mord-weil (Định lý Mordell-Weil cho đường cong eliptic)
Cho $K$ là một trường số và $E$ là một đường cong eliptic trên $K$.

(a) Với mọi số nguyên $m \geq 2$, nhóm $E(K)/mE(K)$ hữu hạn.

(b) Nhóm $E(K)$ hữu hạn sinh.
:::

Phần (a) là định lý Mordell-Weil yếu, và phần (b) là **định lý Mordell-Weil**. Cả hai được chứng minh trong [@silverman2009, Sections VIII.1 and VIII.6]. Chứng minh của (b) chạy định lý xuống thang với một độ cao trên $K$ dùng mọi giá trị tuyệt đối của $K$. Chứng minh của (a) cần nhóm lớp và các đơn vị của các trường số $K(E[m])$.

Nhóm $E(K)$ là **nhóm Mordell-Weil** của $E$ trên $K$. Theo @thm:fab-structure, nó là $\mathbb{Z}^r \times E(K)_{\mathrm{tors}}$, và $r$ là hạng của $E$ trên $K$. Nhóm này phụ thuộc vào trường. Đường cong $y^2 = x^3 - 2x$ của @ex:mord-x3-minus-2x có hạng 1 trên $\mathbb{Q}$. Trên $\mathbb{Q}(i)$ nó có các điểm mới, chẳng hạn $(-2, 2i)$, ảnh của $(2, 2)$ qua $(x, y) \mapsto (-x, iy)$.

::: check chk:mord-general
1. Với $f(x) = x^3 - 2$, bậc $[K : \mathbb{Q}]$ của trường phân rã bằng bao nhiêu?
2. Trong chứng minh của @lem:mord-kernel, vì sao $\sigma(Q_P)$ thuộc $E(K)$?
3. Vì sao $(x, y) \mapsto (-x, iy)$ biến $y^2 = x^3 - 2x$ thành chính nó?
:::
