---
title: "Các tôpô Lawvere-Tierney"
source: content/F10-topos-theory/08-lawvere-tierney/index.md
source_hash: "810d6c7b"
translator: agent
reviewed_by: ""
---

Khoảng mở bỏ đi điểm giữa và toàn bộ khoảng chỉ khác nhau một điểm, và với nhiều câu hỏi thì điểm đó không quan trọng. Trong các bó trên đường thẳng, “không không” lấp vào một điểm như vậy. Nó bảo toàn giá trị đúng, lần áp dụng thứ hai không làm gì thêm, và nó giao hoán với “và”. Chương này chỉ ra rằng mỗi toán tử trên các giá trị chân lý có ba quy tắc này cho một topos mới, topos các bó đối với toán tử đó. @fig:lawt-opening cho ví dụ đầu tiên.

::: figure fig:lawt-opening {fig=f10-lawt-opening width=0.9}
Trên: tập mở $U = (0, \tfrac12) \cup (\tfrac12, 1)$ của đường thẳng. Giữa: $\neg U$, phần trong của phần bù của $U$. Dưới: $\neg\neg U = (0, 1)$, với điểm giữa đã được lấp vào. Chương trình tính $\neg U$ và $\neg\neg U$ trên một lưới, như các phần trong của phần bù, và kiểm tra rằng $\neg\neg U$ chứa $\tfrac12$ và $\neg\neg\neg U = \neg U$.
:::

Mục 8.1 tính “không không” trên đường thẳng. Mục 8.2 định nghĩa các toán tử và chứng minh rằng một toán tử, một bao đóng phổ dụng và một vật con các giá trị chân lý trù mật là cùng một dữ liệu. Mục 8.3 chỉ ra rằng với các tiền bó, các toán tử chính là các tôpô Grothendieck. Mục 8.4 đến Mục 8.6 định nghĩa các bó đối với một toán tử, dựng bó liên kết, và chứng minh rằng các bó tạo thành một topos và rằng các topos con chính là các toán tử. Mục 8.7 phân tích mỗi cấu xạ hình học thành một phép toàn ánh, tiếp theo là một phép nhúng. Mục 8.8 xét “không không”, và Mục 8.9 xét các topos con mở và đóng và một topos con không có điểm nào.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một toán tử trên $\Omega$, và chuyển qua lại giữa một toán tử, bao đóng phổ dụng của nó và các giá trị chân lý trù mật của nó;
- cho các toán tử trên một topos tiền bó tương ứng với các tôpô Grothendieck, và tính mọi toán tử cho một phạm trù hữu hạn;
- thử xem một vật có thỏa mãn điều kiện bó của một toán tử hay không, và dựng bó liên kết của nó;
- chứng minh rằng các bó đối với một toán tử tạo thành một topos, và rằng các topos con của một topos chính là các toán tử trên nó;
- phân tích một cấu xạ hình học thành một phép toàn ánh, tiếp theo là một phép nhúng, và tính toán tử của một ánh xạ giữa các không gian;
- chứng minh rằng các bó đối với “không không” tạo thành topos con trù mật nhỏ nhất, và rằng topos này là Boole;
- liệt kê các topos con của một topos tiền bó hữu hạn, và cho biết topos con nào mở và topos con nào đóng.

## Kiến thức cần có

Từ Chương 1 bạn cần các sàng, bộ phân loại của các tiền bó và các đại số Heyting (@def:pshf-sieve, @thm:pshf-classifier, @def:pshf-heyting-algebra). Từ Chương 2 bạn cần các tôpô, các bó và các tôpô trên một tập sắp thứ tự bộ phận hữu hạn (@def:gtop-topology, @prop:gtop-saturation, @def:gtop-sheaf, @prop:gtop-matching-map, @thm:gtop-finite-poset), tôpô trù mật (@def:gtop-dense) và các phần tử chính quy (@prop:gtop-regular-elements). Từ Chương 3 bạn cần các sàng đóng và bộ phân loại của các bó (@lem:shfs-closure, @thm:shfs-classifier), phép dựng cộng (@lem:shfs-plus-presheaf, @thm:shfs-sheafification), các topos Grothendieck (@def:shfs-grothendieck-topos) và bổ đề so sánh (@thm:shfs-comparison, @ex:shfs-poset-dense). Từ Chương 5 bạn cần bộ phân loại, các ảnh và tính cân bằng (@def:etop-classifier, @thm:etop-image, @prop:etop-balanced), và cách đặc trưng một topos (@thm:etop-ccc). Bạn cũng cần các toàn cấu và tính khớp (@lem:etop-epi-stable, @prop:etop-exactness), các vật tập lũy thừa và các đối giới hạn hữu hạn (@lem:etop-power-exponential, @cor:etop-finite-colimits), cấu trúc Heyting của $\Omega$ (@prop:etop-internal-heyting) và các topos Boole (@thm:etop-boolean-forms). Từ Chương 7 bạn cần các cấu xạ hình học, các điểm của một không gian và khái niệm đủ điểm (@def:gmor-geometric-morphism, @thm:gmor-points-space, @def:gmor-enough-points, @prop:gmor-no-points). Một bài tập dùng các tổng của Chương 4 (@prop:gira-sums). Từ F6 bạn cần các phép liên hợp (@thm:adj-reflective, @thm:adj-unique, @prop:adj-compose).
