---
title: "Ánh xạ giữa các thế giới"
source: content/F10-topos-theory/07-geometric-morphisms/01-gmor-opening.md
source_hash: "6fad35f4"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục $h \colon X \to Y$ chuyển các bó theo hai chiều. F6 đã dựng ảnh trực tiếp $h_\ast \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ và ảnh ngược $h^{-1} \colon \mathsf{Sh}(Y) \to \mathsf{Sh}(X)$, và đã chứng minh $h^{-1} \dashv h_\ast$ (@def:shv-images, @thm:shv-image-adjunction). Chương này lấy cặp $h^{-1} \dashv h_\ast$ làm mẫu cho một ánh xạ giữa hai topos. Ánh xạ đi theo chiều của $h$, tức là chiều của ảnh trực tiếp.

## Một điểm và thớ của nó

Một điểm $x$ của $X$ là một ánh xạ liên tục $x \colon 1 \to X$ từ không gian có một điểm. Một bó trên $1$ là một tập, nên $\mathsf{Sh}(1) \simeq \mathsf{Set}$. Ảnh ngược của một bó $F$ theo $x$ là bó hóa của tiền bó $U \mapsto \operatorname{colim}_{V \supseteq x(U)} F(V)$ trên $1$. Trên tập mở $1$, đối giới hạn này là thớ $F_x$ (@def:shv-stalk). Trên tập mở $\varnothing$, tập $V$ nhỏ nhất là $\varnothing$, nên đối giới hạn là $F(\varnothing) = 1$. Tiền bó này đã là một bó. Vậy $x^{-1} F = F_x$. Ảnh trực tiếp của một tập $A$ là bó $U \mapsto A$ khi $x \in U$ và $U \mapsto 1$ khi $x \notin U$. Đó là bó chọc trời $x_\ast A$ của @def:shv-skyscraper. Vậy hàm tử thớ có một liên hợp phải, và một điểm của $X$ cho một ánh xạ giữa các topos $\mathsf{Set} \to \mathsf{Sh}(X)$.

Điều này gợi ý một định nghĩa. Một điểm của một topos $\mathcal{E}$ nên là một ánh xạ $\mathsf{Set} \to \mathcal{E}$, tức là một hàm tử $\mathcal{E} \to \mathsf{Set}$ có một liên hợp phải và bảo toàn các giới hạn hữu hạn. Mục 7.6 chỉ ra rằng với một không gian sober, các lớp đẳng cấu của các điểm theo nghĩa này là các điểm của không gian. Với các topos khác, định nghĩa mới tìm ra những điểm mà không không gian nào có.

## Hai điểm của topos các đồ thị

Nhắc lại phạm trù $\mathbb{G}$ với các vật $V$ và $E$ và các mũi tên $s, t \colon V \to E$. Một tiền bó $X$ trên $\mathbb{G}$ là một đồ thị. Có hai cách tự nhiên để nhìn nó từ một điểm duy nhất: qua tập $X(V)$ các đỉnh của nó, và qua tập $X(E)$ các cạnh của nó.

Cho $i \colon 1 \to \mathbb{G}$ chọn $V$. Khi đó $i^\ast X = X(V)$, và @thm:pshf-change-of-base cho liên hợp phải $i_\ast$. Theo @ex:pshf-vertices, $i_\ast S$ là đồ thị $K(S)$ có tập đỉnh $S$ và một cạnh từ $a$ đến $b$ cho mỗi cặp $(a, b)$. Vậy $\operatorname{ev}_V = i^\ast$ là ảnh ngược của một ánh xạ $\mathsf{Set} \to \mathsf{PSh}(\mathbb{G})$. Nó bảo toàn mọi giới hạn và mọi đối giới hạn, vì các giới hạn và các đối giới hạn được tính tại từng giai đoạn.

Bây giờ cho $j \colon 1 \to \mathbb{G}$ chọn $E$. Khi đó $j^\ast X = X(E)$. Công thức của @thm:pshf-change-of-base cho $j_\ast S(V) = \operatorname{Hom}(j^\ast \mathsf{y}(V), S)$, và $j^\ast \mathsf{y}(V) = \mathbb{G}(E, V)$ là rỗng. Vậy $j_\ast S$ có một đỉnh. Các cạnh của nó là các ánh xạ từ $j^\ast \mathsf{y}(E) = \{1_E\}$ vào $S$, nên $j_\ast S$ là một đỉnh với một khuyên cho mỗi phần tử của $S$.

Nguồn của một cạnh cho một ánh xạ $\sigma_X \colon X(E) \to X(V)$, $e \mapsto e \cdot s$, và một ánh xạ đồ thị bảo toàn các nguồn. Vậy $\sigma$ là một phép biến đổi tự nhiên $\operatorname{ev}_E \Rightarrow \operatorname{ev}_V$ giữa các ảnh ngược. Đích cho một phép biến đổi thứ hai. @fig:gmor-opening vẽ cả hai. Mục 7.6 chứng minh rằng, sai khác một đẳng cấu, topos các đồ thị không có điểm nào khác. Mục đó cũng chứng minh rằng $\sigma$, ánh xạ của các đích và các phép đồng nhất là các phép biến đổi duy nhất giữa hai điểm này.

Mục 7.2 định nghĩa các cấu xạ hình học và các phép biến đổi giữa chúng. Mục 7.3 và Mục 7.4 mô tả các cấu xạ hình học vào một topos tiền bó bằng các hàm tử phẳng và bằng ba điều kiện lọc. Mục 7.5 thêm một tôpô và xét các khung. Mục 7.6 đến Mục 7.8 nghiên cứu các điểm: cách tính chúng, các topos có đủ điểm và các topos không có điểm, và định lý Deligne. Mục 7.9 xét các torsor và các cấu xạ étale.

::: check chk:gmor-opening
Cho $X = \mathsf{y}(E)$, đồ thị có hai đỉnh và một cạnh giữa chúng. Tính $\operatorname{ev}_V X$, $\operatorname{ev}_E X$ và hai ánh xạ $\sigma_X$ và $\tau_X$. Sau đó mô tả đồ thị $i_\ast \{a, b\}$.
:::
