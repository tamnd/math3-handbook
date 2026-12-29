---
title: "Tôpô Grothendieck và site"
source: content/F10-topos-theory/02-topologies-sites/index.md
source_hash: "8bf4113d"
translator: agent
reviewed_by: ""
---

Lấy ba khoảng mở phủ một khoảng $U$ của đường thẳng. Một hàm liên tục trên $U$ cũng chính là ba hàm liên tục trên ba khoảng ấy, trùng nhau tại nơi hai khoảng gặp nhau. @fig:gtop-opening cho thấy rằng quy tắc này không bao giờ nhìn vào một điểm. Nó chỉ dùng thông tin họ tập mở nào phủ tập mở nào, và ba sự kiện về các phủ.

::: figure fig:gtop-opening {fig=f10-gtop-opening width=0.95}
Ba sự kiện về các phủ. (a) Các khoảng mở $U_1$, $U_2$, $U_3$ phủ khoảng $U$. (b) Vết của chúng trên một khoảng nhỏ hơn $V$ phủ $V$. Ở đây $U_3$ không để lại vết nào. (c) Mỗi $U_i$ có một phủ bởi hai khoảng nhỏ hơn, và sáu khoảng nhỏ ấy cùng nhau phủ $U$. Chương trình kiểm tra mỗi hợp.
:::

Alexander Grothendieck biến ba sự kiện này thành một định nghĩa. Một tôpô Grothendieck trên một phạm trù nhỏ cho biết, với mỗi vật, những sàng nào trên vật ấy phủ nó. Các vật không cần là tập mở, và chúng không cần có điểm. Một vành $R$ với các phần tử $f_1, \dots, f_n$ sinh ra iđêan đơn vị được phủ bởi các vành $R[1/f_i]$, và phủ này thỏa mãn cùng ba sự kiện ấy.

Mục 2.2 đến 2.4 đưa ra định nghĩa, bằng sàng và bằng họ các mũi tên. Mục 2.5 nghiên cứu các khung (frame). Mục 2.6 và 2.7 nghiên cứu các bó trên một site, tức là trên một phạm trù nhỏ cùng với một khái niệm phủ. Mục 2.8 dựng một site các vành, và Mục 2.9 tìm mọi tôpô trên một tập sắp thứ tự bộ phận hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem một tập các sàng có phải là một tôpô Grothendieck không, và tìm tôpô mà một họ các phủ sinh ra;
- kiểm tra điều kiện bó trên một site, bằng sàng hoặc bằng các họ của một cơ sở;
- tính các bó đối với tôpô tầm thường, tôpô trù mật và tôpô nguyên tử trong các ví dụ nhỏ;
- tìm tôpô chính tắc của một phạm trù, và chứng minh rằng một tôpô là dưới chính tắc;
- chứng minh rằng phủ của một vành bởi các vành $R[1/f_i]$ thỏa mãn điều kiện bó đối với các tiền bó biểu diễn được;
- liệt kê mọi tôpô trên một tập sắp thứ tự bộ phận hữu hạn bằng các tập con của tập ấy.

## Kiến thức cần có

Bạn cần Chương 1: các tiền bó với phép hạn chế $x \cdot f$ (@def:pshf-stages), các sàng và kéo lùi của chúng (@def:pshf-sieve), và các sàng xem như các tiền bó con của một tiền bó biểu diễn được (@prop:pshf-omega-forced). Từ F6 bạn cần bổ đề Yoneda (@thm:yon-lemma), các bó trên một không gian (@def:shv-sheaf), các đối giới hạn và các liên thông Galois (@def:adj-galois). Từ A4 bạn cần các vành, các iđêan và các vành thương (@def:rng-generated-ideal, @prop:rquo-universal), và từ G1 bạn cần các không gian tôpô (@def:tsp-topology).
