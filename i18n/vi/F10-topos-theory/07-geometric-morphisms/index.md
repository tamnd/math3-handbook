---
title: "Cấu xạ hình học và điểm"
source: content/F10-topos-theory/07-geometric-morphisms/index.md
source_hash: "5bfb07a8"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục giữa các không gian chuyển các bó theo cả hai chiều, bằng ảnh trực tiếp và bằng ảnh ngược. Chương này lấy một cặp hàm tử như vậy làm khái niệm ánh xạ giữa các topos. Một ánh xạ từ topos các tập vào một topos là một điểm, và ảnh ngược của nó lấy các thớ. Có những topos có các điểm mà chúng cần, có những topos có các điểm mà không không gian nào có, và có những topos không có điểm nào. @fig:gmor-opening cho ví dụ đầu tiên, hai điểm của topos các đồ thị.

::: figure fig:gmor-opening {fig=f10-gmor-opening width=0.9}
Bên trái: một đồ thị $X$ với ba đỉnh và bốn cạnh. Bên phải: những gì hai điểm nhìn thấy. Điểm đỉnh nhìn thấy tập $X(V)$, và điểm cạnh nhìn thấy tập $X(E)$. Các ánh xạ nguồn và đích $X(E) \to X(V)$ được vẽ thành các mũi tên; chúng tự nhiên theo $X$, nên chúng là các phép biến đổi giữa hai điểm. Chương trình kiểm tra rằng các ánh xạ nguồn và đích giao hoán với mỗi ánh xạ đồ thị mà nó thử.
:::

Mục 7.1 tìm hai điểm của topos các đồ thị. Mục 7.2 định nghĩa các cấu xạ hình học và các phép biến đổi giữa chúng. Mục 7.3 và Mục 7.4 mô tả các ánh xạ vào một topos tiền bó bằng các hàm tử phẳng (flat functor) và bằng ba điều kiện lọc, và Mục 7.5 thêm một tôpô và xét các khung. Mục 7.6 tính các điểm của các topos tiền bó và của các không gian, Mục 7.7 hỏi khi nào có đủ điểm, và Mục 7.8 chứng minh định lý Deligne. Mục 7.9 xét các topos lát cắt và các torsor.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một cấu xạ hình học và các phép biến đổi giữa các cấu xạ hình học, và tính cả hai cho các ánh xạ giữa các không gian, cho phép đổi giai đoạn và cho các topos lát cắt;
- chứng minh định lý Diaconescu, định lý phân loại các ánh xạ vào một topos tiền bó bằng các hàm tử phẳng, và thử tính phẳng bằng các điều kiện lọc;
- tính các điểm của một topos tiền bó và của các bó trên một không gian, và nhận biết khi nào một không gian là sober;
- thử xem một site có đủ điểm hay không, và chứng minh rằng các bó trên một đại số Boole đầy đủ không có nguyên tử thì không có điểm nào;
- chứng minh rằng một topos có một site mạch lạc thì có đủ điểm;
- phân loại các ánh xạ vào một topos lát cắt và vào topos các $G$-tập bằng các phần tử toàn cục và bằng các torsor.

## Kiến thức cần có

Từ Chương 1 bạn cần phép đổi giai đoạn (@thm:pshf-change-of-base). Từ Chương 2 bạn cần các tôpô, tôpô hợp và tôpô trù mật (@def:gtop-topology, @prop:gtop-join-topology, @def:gtop-dense), các phần tử chính quy (@prop:gtop-regular-elements) và site Zariski (@prop:gtop-zariski-basis). Từ Chương 3 bạn cần phép bó hóa và các toàn cấu của các bó (@thm:shfs-sheafification, @thm:shfs-epi, @cor:shfs-balanced, @prop:shfs-local-iso). Từ Chương 4 bạn cần các tổng và các liên hợp phải trong một topos Grothendieck (@lem:gira-sum-pullback, @cor:gira-adjoint) và các topos lát cắt (@thm:gira-slice). Từ Chương 5 bạn cần các hàm tử kéo lùi (@thm:etop-pullback-functor) và các số tự nhiên (@prop:etop-nno-grothendieck). Từ F6 bạn cần các phép liên hợp (@prop:adj-compose, @thm:adj-reflective), mở rộng Kan dọc theo phép nhúng Yoneda (@thm:kan-yoneda-extension), các đối giới hạn lọc (@prop:lim-filtered-set, @thm:lim-filtered-commute) và các bó trên một không gian (@def:shv-stalk, @thm:shv-image-adjunction).
