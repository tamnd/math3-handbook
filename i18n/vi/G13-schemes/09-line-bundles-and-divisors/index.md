---
title: "Phân thớ đường và ước"
source: content/G13-schemes/09-line-bundles-and-divisors/index.md
source_hash: "560b030b"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}[\sqrt{-5}]$, iđêan $P = (2, 1 + \sqrt{-5})$ có hai phần tử sinh, và không phần tử đơn lẻ nào sinh ra nó. Nhưng $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Vậy nếu $3$ khả nghịch thì $2$ là một bội của $1 + \sqrt{-5}$, và một phần tử sinh là đủ. Nếu $2$ khả nghịch thì $2$ sinh ra iđêan. Mỗi iđêan nguyên tố của vành thỏa mãn một trong hai điều kiện ấy. Vậy $P$ có một phần tử sinh ở gần mỗi điểm của phổ, nhưng không có một phần tử sinh nào như vậy trên cả phổ (@fig:lbd-opening).

::: figure fig:lbd-opening {fig=g13-lbd-opening width=0.95}
Vành $\mathbb{Z}[\sqrt{-5}]$ được vẽ như một dàn, với $1$ hướng sang phải và $\sqrt{-5}$ hướng lên trên. Mọi dấu, trừ các dấu nhỏ, là các phần tử của $P = (2, 1 + \sqrt{-5})$. Trong hình bên trái, các dấu tô đặc là các bội của $2$, chiếm một nửa $P$. Trong hình bên phải, chúng là các bội của $1 + \sqrt{-5}$, chiếm một phần ba $P$. Vậy phần tử sinh thứ nhất là đủ ở nơi $2$ khả nghịch, và phần tử sinh thứ hai là đủ ở nơi $3$ khả nghịch.
:::

Một đối tượng trông giống như vành ở gần mỗi điểm, nhưng không giống như vậy trên cả không gian, là một phân thớ đường. Chương này nghiên cứu các phân thớ đường trên các lược đồ theo ba cách. Cách thứ nhất là đại số: chúng lập thành một nhóm với tích tensor, và với vành các số nguyên của một trường số, nhóm này là nhóm lớp. Cách thứ hai là hình học: một phân thớ đường cùng một lát cắt có một tập không điểm, tức là một tổng các tập con đóng có đối chiều một với hệ số nguyên. Những tổng như vậy là các ước. Cách thứ ba là một ứng dụng: một phân thớ đường cùng $n + 1$ lát cắt không có không điểm chung cũng chính là một ánh xạ đến $\mathbb{P}^n$.

Các ước biết được bao nhiêu về các phân thớ đường? Trên một đường cong trơn, chúng biết tất cả. Trên một nón bậc hai, đường thẳng qua đỉnh là một ước không đến từ phân thớ đường nào. Chương này giải thích sự khác nhau đó bằng tính phân tích duy nhất trong các vành địa phương.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một phân thớ đường bằng các phần tử khả nghịch trên các phần giao của một phủ, và từ đó tính các nhóm Picard;
- tìm ước của một hàm hữu tỉ, và chứng minh rằng nó là một tổng hữu hạn;
- tính các nhóm lớp ước bằng cách bỏ đi một tập con đóng;
- chuyển qua lại giữa các ước Cartier, các phân thớ đường và các ước Weil, và nói được khi nào chúng khớp với nhau;
- dựng mọi cấu xạ từ một lược đồ đến không gian xạ ảnh từ một phân thớ đường và các lát cắt;
- quyết định xem một phân thớ đường có dồi dào hay không, và dùng điều đó để nhúng một lược đồ;
- dùng tính chất phổ dụng của phép nổ.

## Kiến thức cần có

Bạn cần các bó tự do địa phương, các bó $\mathcal{O}(d)$ và việc mở rộng các lát cắt từ Chương 8, cùng với Proj, phép nhúng Segre và phép nổ từ Chương 7. Từ Chương 5 bạn cần các lược đồ chuẩn tắc và đối chiều. Từ A7, chương dùng các iđêan nguyên tố liên kết (Chương 4), định lý iđêan chính (Chương 7), các vành định giá rời rạc và các miền Dedekind (Chương 10). Các ước trên đường cong là chủ đề của G7 (Chương 8), còn các phân thớ đường trên đa tạp là chủ đề của G7 (Mục 12.8). Chúng có ích như những hình mẫu, nhưng các chứng minh ở đây không phụ thuộc vào chúng.
