---
title: "Tóm tắt"
source: content/N15-several-complex-variables/07-weierstrass-preparation/summary.md
source_hash: "2bac7d57"
translator: agent
reviewed_by: ""
---

- Các mầm tại $0$ tạo thành vành địa phương $\mathcal{O}_n$ các chuỗi lũy thừa hội tụ (@def:wprp-germ, @prop:wprp-ring). Một phép đổi tọa độ tuyến tính chung làm cho hữu hạn mầm chính quy theo $z_n$ (@lem:wprp-regular).
- Trên một đa đĩa tốt $P' \times D$, một mầm chính quy cấp $k$ có đúng $k$ không điểm trên mỗi $z'$, và các đa đĩa tốt tạo thành một cơ sở lân cận của $0$ (@lem:wprp-good).
- Một mầm chính quy là tích của một phần tử khả nghịch với đúng một đa thức Weierstrass, trên mỗi đa đĩa tốt (@thm:wprp-preparation). Các tổng lũy thừa của các không điểm là các tích phân.
- Mỗi $g$ có dạng $qf + r$ với phần dư bậc nhỏ hơn $k$, và cận $\sup|q| + \sup|r| \le C \sup|g|$ đúng trên các đa đĩa tốt, và cũng đúng ở gần mỗi điểm khác, trên toàn bộ đĩa $D$ (@thm:wprp-division). Một thương hình thức của hai mầm thì hội tụ (@prop:wprp-formal).
- Vành $\mathcal{O}_n$ là vành Noether và là miền phân tích duy nhất (@thm:wprp-noetherian), và là vành địa phương chính quy có chiều $n$ (@cor:wprp-dimension). Các mầm không có nhân tử chung cũng không có nhân tử chung tại các điểm ở gần (@prop:wprp-coprime).
- Một phần tử $F$ của một môđun các mầm là một tổ hợp của các phần tử sinh trên một đa đĩa cố định, với các hệ số không vượt quá $C \sup|F|$ (@thm:wprp-bounds). Vậy các môđun các mầm là đóng (@thm:wprp-closure), và hữu hạn phần tử của một họ sinh ra tất cả (@cor:wprp-families).
- Ở nơi biệt thức khác $0$, các không điểm chỉnh hình địa phương (@prop:wprp-discriminant). Với $n = 2$, các không điểm của một đa thức bất khả quy là các giá trị của một chuỗi chung $h(z^{1/d})$ (@thm:wprp-puiseux), và đa giác Newton cho các số hạng đầu tiên (@prop:wprp-newton).
- Các không điểm tại các điểm khác nhau trên $z' = 0$ cho ta các nhân tử (@lem:wprp-hensel). Sau một phép đổi tọa độ tuyến tính thích hợp, $\mathcal{O}_n/I$ là một mở rộng hữu hạn của $\mathcal{O}_d$ với $d = \dim \mathcal{O}_n/I$ (@thm:wprp-noether).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}_n$ | vành các mầm tại $0$ của các hàm chỉnh hình $n$ biến | @sec:wprp-germs |
| $\mathcal{O}_{n, a}$ | vành các mầm tại một điểm $a \in \mathbb{C}^n$ | @sec:wprp-germs |
| $\mathfrak{m}_n$ | iđêan tối đại của $\mathcal{O}_n$, gồm các mầm có giá trị $0$ tại $0$ | @sec:wprp-germs |
| $\operatorname{ord} f$ | cấp của một mầm $f$, tức bậc nhỏ nhất của một số hạng | @sec:wprp-germs |
| $W$ | một đa thức Weierstrass theo $z_n$ | @sec:wprp-preparation |
| $\hat{\mathcal{O}}_n$ | vành các chuỗi lũy thừa hình thức theo $z_1, \dots, z_n$ | @sec:wprp-division |
| $\Delta$ | biệt thức của một đa thức Weierstrass, một hàm của $z'$ | @sec:wprp-puiseux |
