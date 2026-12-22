---
title: "Ext, Tor và mở rộng"
source: content/A10-homological-algebra/05-ext-tor/index.md
source_hash: "d0367a87"
translator: agent
reviewed_by: ""
---

Hai hàm tử xuất hiện trong mọi phần của đại số: tích tensor và $\operatorname{Hom}$. Mỗi hàm tử làm mất một thứ trong một dãy khớp ngắn. @fig:exto-opening cho thấy cả hai mất mát với $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ và nhóm $\mathbb{Z}/4$. Chương này tính các mất mát đó, Tor và Ext, và giải thích chúng đếm những gì.

::: figure fig:exto-opening {fig=a10-exto-opening width=0.95}
Hai mất mát. Trái: phép nhân với $6$ trên $\mathbb{Z}/4$, với hạt nhân có màu. Phải: đồng cấu $g\colon \mathbb{Z}/4 \to \mathbb{Z}/6$ không có cấu xạ nâng đến $\mathbb{Z}$, vì $4y = 0$ buộc $y = 0$.
:::

Tor đo xoắn và kiểm tra tính phẳng. $\operatorname{Ext}^1$ là nhóm gồm mọi cách dựng một môđun từ hai môđun đã cho, và $\operatorname{Ext}^n$ làm điều tương tự với các dãy khớp có $n$ số hạng ở trong. Với cả hai, ta chứng minh rằng mỗi môđun trên một vành đa thức $n$ biến có một giải thức có độ dài không quá $n$, và ta tìm đồng điều của một phức với các hệ số mới.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\operatorname{Tor}$ và $\operatorname{Ext}$ từ một giải thức của bất kỳ biến nào trong hai biến, và cho mọi nhóm với các nhóm abel hữu hạn sinh;
- đi lại giữa một mở rộng, lớp của nó trong $\operatorname{Ext}^1$ và một đối chu trình, và cộng hai mở rộng;
- mô tả một phần tử của $\operatorname{Ext}^n$ bằng một dãy khớp, và nhân bằng cách ghép dãy;
- viết phức Koszul của một dãy, và tính toán với nó trên một vành đa thức;
- tìm chiều toàn cục của một vành đa thức, và chứng minh định lý syzygy của Hilbert;
- đọc các số Betti và chuỗi Hilbert của một môđun phân bậc từ một giải thức tối tiểu;
- dùng định lý hệ số phổ dụng và định lý Künneth, và nói điều gì trong chúng không tự nhiên.

## Kiến thức cần có

Từ các Chương 1 đến 4 bạn cần [[hom-complex|phức Hom]] và [[tensor-product-of-complexes|tích tensor của các phức]] với các dấu của chúng, và cấu xạ nối (@thm:lexh-long-exact, @prop:lexh-delta-formula). Bạn cũng cần các giải thức xạ ảnh và nội xạ (@thm:resl-comparison, @thm:resl-horseshoe), và các hàm tử dẫn xuất với phép dịch chuyển số chiều (@thm:drvf-long-exact, @prop:drvf-shifting). Từ A6 ta dùng tích tensor của các môđun, các [[flat-module|môđun phẳng]] (@prop:injf-projective-flat) và tiêu chuẩn Baer (@thm:injf-baer).
