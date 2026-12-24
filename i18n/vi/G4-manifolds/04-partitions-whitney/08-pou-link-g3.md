---
title: Phép tam giác phân
source: content/G4-manifolds/04-partitions-whitney/08-pou-link-g3.md
source_hash: "2f62df41"
translator: agent
reviewed_by: ""
---

Một mặt có thể được cắt thành các tam giác, và một đa tạp $n$ chiều có thể được cắt thành các đơn hình $n$ chiều. Mục này phát biểu rằng mọi đa tạp trơn đều có thể được cắt theo cách này, với các đơn hình trơn, và nối kết quả đó với các phép tam giác phân của mặt mà G3 đã dùng.

## Phép tam giác phân trơn

Một đơn hình $k$ chiều trong $\mathbb{R}^N$ là bao lồi của $k + 1$ điểm ở vị trí tổng quát: một đoạn thẳng, một tam giác, một tứ diện, và cứ thế. Một phức đơn hình $K$ là một họ các đơn hình trong $\mathbb{R}^N$ chứa mọi mặt của các thành viên của nó, và trong đó hai thành viên bất kỳ hoặc gặp nhau theo một mặt chung, hoặc hoàn toàn không gặp nhau. Ngoài ra, mỗi điểm có một lân cận chỉ gặp hữu hạn thành viên. Hợp $\lvert K \rvert$ của nó là một tập con đóng của $\mathbb{R}^N$.

::: definition def:pou-triangulation (Phép tam giác phân đa tạp) {lean="none: thư viện này chưa có các phép tam giác phân của đa tạp"}
Cho $M$ là một đa tạp trơn $n$ chiều. Một **phép tam giác phân đa tạp** cho $M$ là một phức đơn hình $K$ cùng với một đồng phôi $t \colon \lvert K \rvert \to M$. Phép tam giác phân này là trơn khi thu hẹp của $t$ lên mỗi đơn hình đóng $\sigma$ của $K$ mở rộng được thành một ánh xạ trơn trên một lân cận của $\sigma$ trong mặt phẳng chứa nó. Ánh xạ này phải có vi phân là đơn ánh tại mỗi điểm của $\sigma$.
:::

Mặt xuyến tròn xoay có một phép tam giác phân trơn với $9$ đỉnh: chia hình vuông $[0, 2\pi]^2$ của các góc thành một lưới $3 \times 3$ hình vuông và cắt mỗi hình vuông theo một đường chéo. Sau đó đưa $18$ tam giác lên mặt xuyến. Lưới cần $3$ hình vuông theo mỗi hướng. Với $2$ hình vuông, hai tam giác khác nhau sẽ có cùng ba đỉnh, điều mà một phức đơn hình không cho phép.

::: theorem thm:pou-triangulation (Đa tạp trơn có phép tam giác phân) {lean="none: Mathlib không có các phép tam giác phân của đa tạp"}
Mọi đa tạp trơn đều có một phép tam giác phân trơn. Hai phép tam giác phân trơn của cùng một đa tạp có các phép chia nhỏ đẳng cấu với nhau như các phức đơn hình.
:::

Cairns chứng minh sự tồn tại cho đa tạp compact năm 1935 [@cairns1935], và Whitehead đưa ra định lý tổng quát cùng với tính duy nhất năm 1940 [@whitehead1940]. Chứng minh nhúng $M$ vào $\mathbb{R}^N$ theo @thm:pou-whitney, cắt $\mathbb{R}^N$ thành các khối lập phương nhỏ ở vị trí tổng quát đối với $M$, và dùng tính hoành để tam giác phân các mảnh của $M$ bên trong mỗi khối lập phương. Ta không trình bày chứng minh này. Các đa tạp tôpô có số chiều từ $4$ trở lên có thể hoàn toàn không có phép tam giác phân nào, nên ở đây cấu trúc trơn là quan trọng.

## Phép tam giác phân của các mặt trong G3 {#sec:pou-link-g3-surfaces link=G3}

G3 cần các phép tam giác phân của một mặt chính quy compact cho định lý Gauss-Bonnet toàn cục, và đã lấy sự tồn tại của chúng từ tôpô (@thm:ggb-triangulations-exist). Theo Chương 1, một mặt chính quy là một đa tạp trơn $2$ chiều. Vậy @thm:pou-triangulation cho nó một phép tam giác phân trơn, với các tam giác có cạnh là các cung trơn và có vi phân là đơn ánh, như G3 đòi hỏi ở các [[triangulation-of-surface|phép tam giác phân]] của nó. Để mỗi tam giác nằm trong một tập thuộc một họ tập mở cho trước, ta chia nhỏ: lặp lại phép chia trọng tâm của một phép tam giác phân đủ nhiều lần thì được các tam giác nhỏ tùy ý.

[[euler-characteristic|Đặc trưng Euler]] $V - E + F$ của G3 (@def:ggb-euler-characteristic) được tính từ một phép tam giác phân như vậy. Với phép tam giác phân của mặt xuyến ở trên, $V - E + F = 9 - 27 + 18 = 0$. G3 đã chỉ ra rằng số này không phụ thuộc vào phép tam giác phân, nhờ định lý Gauss-Bonnet (@thm:ggb-chi-invariant). Chương 10 đọc nó từ đối đồng điều de Rham, dưới dạng tổng đan dấu của số chiều các không gian vectơ do đa tạp xác định, hoàn toàn không cần đến phép tam giác phân.

::: check chk:pou-link-g3
1. Biên của một tứ diện là một phức đơn hình có hợp đồng phôi với $S^2$. Đếm số đỉnh, số cạnh và số tam giác của nó, và tính $V - E + F$.
2. Vì sao phép tam giác phân của mặt xuyến ở trên có $27$ cạnh?
3. Cho $K$ là biên của hình vuông có các đỉnh $(\pm 1, \pm 1)$, gồm bốn cạnh, và cho $t(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert$. Ánh xạ $t$ có phải là một phép tam giác phân trơn của $S^1$ không?
:::
