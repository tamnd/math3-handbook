---
title: "Bó trên một site và bó hóa"
source: content/F10-topos-theory/03-sheaves-sites/index.md
source_hash: "f48ba5ae"
translator: agent
reviewed_by: ""
---

Lấy các hàm liên tục bị chặn trên các tập con mở của đường thẳng. Trên $(-n, n)$, hàm $x$ bị chặn bởi $n$. Các hạn chế này trùng nhau trên các phần giao, và các khoảng phủ đường thẳng. @fig:shfs-opening cho thấy rằng chúng chỉ dán thành chính hàm $x$, và hàm này không bị chặn. Vậy tiền bó các hàm bị chặn thiếu một lát cắt trên đường thẳng. Các tiền bó khác có lỗi ngược lại: hai lát cắt khác nhau trùng nhau gần mỗi điểm.

::: figure fig:shfs-opening {fig=f10-shfs-opening width=0.95}
Các hàm bị chặn trên các khoảng lớn dần. (a) Hàm $x$ trên $(-1, 1)$, $(-2, 2)$ và $(-3, 3)$, với cận $n$ của mỗi mảnh là một đường nét đứt. (b) Các mảnh dán thành hàm $x$ trên đường thẳng, và hàm này không có cận. Chương trình kiểm tra rằng các mảnh trùng nhau trên các phần giao của chúng, và tính cận của mỗi mảnh.
:::

Chương này sửa cả hai lỗi trên mỗi site. Phép dựng cộng của Mục 3.2 đồng nhất các lát cắt trùng nhau địa phương và thêm các lát cắt dán được. Áp dụng hai lần, nó biến mỗi tiền bó thành một bó theo cách tốt nhất. Kết quả là một liên hợp trái $\mathbf{a}$ của phép bao hàm các bó vào các tiền bó, và nó bảo toàn các giới hạn hữu hạn.

Với $\mathbf{a}$, ta tính toán trong $\mathsf{Sh}(\mathcal{C}, J)$. Các giới hạn được tạo theo từng giai đoạn, và các đối giới hạn được tạo theo từng giai đoạn rồi bó hóa. Các toàn cấu là các ánh xạ toàn ánh địa phương. Các sàng đóng tạo thành một vật các giá trị chân lý $\Omega_J$, và các bó con của một bó tạo thành một đại số Heyting đầy đủ. Mục 3.8 cho biết khi nào hai site có cùng các bó. Mục 3.9 tìm ra các tác động liên tục của một nhóm tôpô dưới dạng các bó trên một site.

## Mục tiêu

Sau chương này bạn có thể:

- tính phép dựng cộng và bó liên kết của một tiền bó trên một site hữu hạn;
- quyết định, bằng tính đơn ánh địa phương và tính toàn ánh địa phương, xem phép bó hóa có biến một ánh xạ thành một đẳng cấu không;
- tính các giới hạn, các đối giới hạn, các vật lũy thừa, các đơn cấu và các toàn cấu trong một phạm trù các bó;
- tìm các sàng đóng của một site, và dùng chúng để phân loại các bó con;
- tính các hợp, các phép kéo theo, các ảnh và các ảnh phổ dụng của các bó con;
- thay một site bằng một site nhỏ hơn có cùng các bó, và mô tả các tác động nhóm liên tục dưới dạng các bó.

## Kiến thức cần có

Bạn cần Chương 2: các họ tương thích (@def:gtop-matching), các tôpô và các site (@def:gtop-topology), các sàng lớn hơn và các phép giao (@prop:gtop-saturation), các bó và các tiền bó tách (@def:gtop-sheaf), tôpô nguyên tử (@def:gtop-atomic), các cơ sở (@prop:gtop-sheaf-basis) và các tôpô $J_X$ trên một tập sắp thứ tự bộ phận (@thm:gtop-finite-poset). Từ Chương 1 bạn cần các sàng (@def:pshf-sieve), các tiền bó con (@def:pshf-subpresheaf) và bộ phân loại của các tiền bó (@thm:pshf-classifier). Từ F6 bạn cần các đối giới hạn lọc của các tập hợp và sự giao hoán của chúng với các giới hạn hữu hạn (@prop:lim-filtered-set, @thm:lim-filtered-commute), các phép liên hợp từ các mũi tên phổ dụng (@thm:adj-universal-arrows), tiêu chuẩn cho một tương đương (@thm:eqv-criterion) và các bó trên một không gian (@def:shv-sheaf). Từ G1 bạn cần các nhóm tôpô (@def:spq-topological-group).
