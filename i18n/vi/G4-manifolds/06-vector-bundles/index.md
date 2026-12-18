---
title: Phân thớ vectơ
source: content/G4-manifolds/06-vector-bundles/index.md
source_hash: "740c9ff8"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm của một đường tròn, hãy dựng đứng một bản sao của đường thẳng thực. Các đường thẳng này lấp đầy một mặt trụ, hình (a) của @fig:vbd-opening. Bây giờ cho các đường thẳng xoay chậm khi ta đi một vòng, sao cho sau một vòng mỗi đường thẳng đã lộn ngược. Chúng lấp đầy một dải Möbius, hình (b). Gần mỗi điểm, hai bức tranh trông giống nhau: một cung ngắn của đường tròn với một đường thẳng trên mỗi điểm, tức là một dải. Sự khác biệt mang tính toàn cục. Trên mặt trụ, đường ở độ cao $1$ chạy một vòng mà không gặp đường tròn. Trên dải Möbius, mỗi đường cong chạy một vòng và gặp mỗi đường thẳng đúng một lần đều phải cắt đường tròn, như đường cong trong hình (b).

::: figure fig:vbd-opening {fig=g4-vbd-opening width=1.0}
(a) Mặt trụ $S^1 \times \mathbb{R}$ xem như một họ các đường thẳng trên đường tròn, với lát cắt ở độ cao $1$, lát cắt này không có không điểm. (b) Dải Möbius, trong đó đường thẳng lộn ngược một lần khi ta đi một vòng, với một lát cắt cắt qua lát cắt không, tức là đường tròn ở giữa.
:::

Một phân thớ vectơ trên một đa tạp $M$ là một họ như vậy. Nó có một không gian vectơ $E_p$ cho mỗi điểm $p$, ghép lại thành một đa tạp $E$ trông giống một tích $U \times \mathbb{R}^k$ trên các tập mở nhỏ $U$. Phân thớ tiếp xúc của Chương 2 là ví dụ đầu tiên, với $E_p = T_pM$. Phân thớ đối tiếp xúc là một ví dụ khác, và họ các đường pháp tuyến của một mặt trong $\mathbb{R}^3$ cũng vậy. Trên $\mathbb{R}P^n$ có một phân thớ mà thớ trên mỗi đường thẳng chính là đường thẳng đó.

Hai tích địa phương được dán với nhau bằng các ma trận khả nghịch, gọi là các hàm chuyển, và các hàm này tuân theo một quy tắc trên phần giao của ba tập, gọi là điều kiện đối chu trình. Ngược lại, mỗi họ ma trận tuân theo quy tắc đó đều dán thành một phân thớ. Một phân thớ là tầm thường khi trên toàn cục nó là một tích $M \times \mathbb{R}^k$. Điều này xảy ra đúng khi có $k$ lát cắt tạo thành một cơ sở tại mỗi điểm. Các phân thớ tiếp xúc của $S^1$, $T^2$ và $S^3$ là tầm thường, còn phân thớ tiếp xúc của $S^2$ thì không. Chứng minh trong chương này đọc ra một con số từ hàm chuyển của $TS^2$ dọc theo xích đạo: ma trận quay hai vòng khi ta đi một vòng.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa một phân thớ vectơ trơn bằng các tầm thường hóa địa phương, và nhận ra $TM$, $T^*M$, dải Möbius và các phân thớ chính tắc là những ví dụ;
- tính các hàm chuyển, kiểm tra điều kiện đối chu trình, và dựng một phân thớ từ một đối chu trình;
- quyết định xem một phân thớ có tầm thường không bằng một khung toàn cục, và chứng minh rằng $TS^1$, $TT^2$ và $TS^3$ là tầm thường;
- lập các phân thớ con, tổng Whitney, phân thớ đối ngẫu, tích tensor, phân thớ Hom và phân thớ kéo lùi, và tính các hàm chuyển của chúng;
- mô tả phân thớ pháp của một đa tạp con của $\mathbb{R}^n$, và chứng minh định lý lân cận ống cho các đa tạp con compact;
- dựng các phân thớ trên $S^2$ bằng phép dán, và chứng minh bằng số vòng quấn của hàm dán rằng $TS^2$ không tầm thường;
- phân loại các phân thớ đường thẳng trên đường tròn;
- kiểm tra điều kiện đối chu trình và tính bậc của một phép dán bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần đa tạp trơn và bổ đề bản đồ (@def:smf-smooth-manifold, @thm:smf-chart-lemma), các bản đồ chiếu nổi của $S^2$ (@prop:smf-stereographic-transition), các không gian xạ ảnh và các đa tạp Grassmann (@def:smf-real-projective-space, @def:smf-grassmannian). Từ Chương 2, bạn cần ánh xạ trơn và vi phôi (@def:tgt-smooth-map, @def:tgt-diffeomorphism), quy tắc đổi thành phần @eq:tgt-change-components, phân thớ tiếp xúc và phân thớ đối tiếp xúc (@def:tgt-tangent-bundle, @def:tgt-cotangent-bundle) và định lý hàm ngược (@thm:tgt-inverse-function). Từ Chương 3, bạn cần đa tạp con nhúng và không gian tiếp xúc của chúng (@def:sie-embedded-submanifold, @prop:sie-tangent-subspace) và tập mức chính quy (@thm:sie-regular-level-set). Từ Chương 4, bạn cần phân hoạch đơn vị (@thm:pou-partition-exists), và từ Chương 5, bạn cần trường vectơ (@def:vff-vector-field) và các trường của $\mathbb{R}^N$ tiếp xúc với một đa tạp con (@prop:vff-restriction). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] và [[tensor-product|tích tensor]], từ G1, bạn cần dải Möbius như một không gian thương (@fig:spq-mobius), và từ N2, bạn cần [[winding-number|số vòng quấn]] của một đường cong đóng quanh một điểm.
