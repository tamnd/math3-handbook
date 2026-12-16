---
title: Tính compact
source: content/G1-topology/05-compact-spaces/index.md
source_hash: "16af1b73"
translator: agent
reviewed_by: ""
---

N3 định nghĩa không gian mêtric compact qua các phủ: mỗi phủ bởi các tập mở có một phủ con hữu hạn. Định nghĩa này chỉ dùng các tập mở, nên nó có nghĩa trong mọi không gian tôpô. @fig:tcpt-opening cho thấy sự khác nhau giữa $[0, 1]$, nơi mỗi phủ mở có một phủ con hữu hạn, và $(0, 1]$, nơi có một phủ không có phủ con hữu hạn nào.

::: figure fig:tcpt-opening {fig=g1-tcpt-opening width=0.9}
Trên: một phủ mở của $[0, 1]$ bởi các khoảng, với một phủ con hữu hạn tô màu nhấn. Dưới: phủ của $(0, 1]$ bởi các khoảng $(1/n, 2]$. Mỗi phần hữu hạn của nó bỏ sót các điểm gần $0$.
:::

Trong một không gian mêtric, tính compact có nhiều dạng: qua các phủ, qua các dãy, và qua tính hoàn toàn bị chặn cùng tính đầy đủ. Trong một không gian tôpô các dạng này tách rời nhau, và dạng qua phủ là dạng chuyển sang tốt nhất. Nó đi cùng một tính chất tách mà các không gian mêtric có còn các không gian tổng quát có thể không có: hai điểm nằm trong hai tập mở rời nhau. Chương này nghiên cứu hai tính chất đó cùng nhau. Các tập compact của một không gian như vậy là đóng, các song ánh liên tục từ một không gian compact thường là phép đồng phôi, và tích hữu hạn của các không gian compact là compact. Sau đó ta so sánh các dạng khác của tính compact, với các số thứ tự đếm được làm ví dụ chính. Cuối chương ta làm cho một không gian trở thành compact bằng cách thêm một điểm, và ta nghiên cứu các ánh xạ kéo các tập compact về các tập compact.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một không gian là compact qua các phủ hay qua các tập đóng có tính chất giao hữu hạn;
- dùng các sự kiện về tập compact của không gian Hausdorff: chúng là đóng, ảnh liên tục của chúng là compact, và một song ánh liên tục từ một không gian compact vào một không gian Hausdorff là một phép đồng phôi;
- chứng minh rằng một tích hữu hạn các không gian compact là compact bằng bổ đề ống;
- phân biệt tính compact với tính compact theo điểm tụ, tính compact đếm được và tính compact theo dãy, với một ví dụ cho mỗi sự khác nhau;
- dựng compact hóa một điểm của một không gian Hausdorff compact địa phương, và nhận ra nó là một mặt cầu khi không gian là $\mathbb{R}^n$;
- kiểm tra một ánh xạ có riêng hay không, và dùng các ánh xạ riêng như những ánh xạ đóng.

## Kiến thức cần có

Từ N3 bạn cần các phủ mở, các không gian mêtric compact và tính compact theo dãy. Bạn cũng cần tính chất giao hữu hạn và định lý Heine-Borel (@def:cpt-open-cover, @def:cpt-compact, @def:cpt-sequentially-compact, @def:cpt-fip, @thm:cpt-heine-borel), cùng các sự kiện về ánh xạ liên tục trên không gian mêtric compact (@thm:mcont-compact-image, @thm:mcont-compact-bijection). Từ F3 bạn cần số thứ tự không đếm được đầu tiên $\omega_1$ (@sec:wo-countable). Từ các chương 1 đến 3 bạn cần tập đóng, điểm giới hạn, tôpô thứ tự, phép đồng phôi, ánh xạ đóng, không gian con và tích (@def:tsp-closed, @def:tsp-limit-point, @def:tsp-order-topology, @def:tmap-homeomorphism, @def:tmap-closed-map, @def:spq-subspace, @def:spq-product).
