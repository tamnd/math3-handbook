---
title: "Các bó tựa mạch lạc"
source: content/G13-schemes/08-quasi-coherent-sheaves/index.md
source_hash: "ac0735b5"
translator: agent
reviewed_by: ""
---

Iđêan $(x, y)$ của $k[x, y]$ gồm các đa thức triệt tiêu tại gốc tọa độ. Gần một điểm $P$ của mặt phẳng, iđêan này cần bao nhiêu phần tử sinh? Nếu $P$ không phải là gốc tọa độ thì $x$ hoặc $y$ khả nghịch gần $P$, và một phần tử sinh là đủ. Tại gốc tọa độ bạn cần hai (@fig:qcoh-opening). Vậy một môđun cho một họ các không gian vectơ trên mặt phẳng, và số chiều của chúng không phải là hằng số.

::: figure fig:qcoh-opening {fig=g13-qcoh-opening width=0.8}
Số phần tử sinh mà iđêan $(x, y)$ cần ở gần các điểm của mặt phẳng trên $\mathbb{F}_7$. Tọa độ ngang và tọa độ dọc đi từ $-3$ đến $3$. Số này là $1$ tại $48$ điểm và là $2$ tại gốc tọa độ.
:::

Bằng cách này, một môđun trên một vành $A$ trở thành một đối tượng trên không gian $\operatorname{Spec} A$. Chương này dựng đối tượng ấy. Nó là một bó, các lát cắt của nó trên $D(f)$ là các phần tử của $M_f$, và thớ thặng dư của nó tại một điểm là một không gian vectơ trên trường thặng dư. Trên một lược đồ không afin, ta dán các bó như vậy. Kết quả là một *bó tựa mạch lạc*. Các bó này đối với một lược đồ cũng như các môđun đối với một vành.

Ba câu hỏi dẫn dắt chương này. Những phép toán nào với các môđun vẫn còn sau khi dán? Số chiều của các thớ thặng dư nói gì về bó? Và làm thế nào để tìm các lát cắt trên không gian xạ ảnh, nơi các hàm chỉ là các hằng số?

## Mục tiêu

Sau chương này, bạn có thể:

- làm một bó từ một môđun, và lấy lại môđun từ bó;
- quyết định xem một bó môđun cho trước có tựa mạch lạc hay không;
- tính ảnh trực tiếp, kéo lùi, tích tensor và thớ thặng dư của các bó tựa mạch lạc;
- mô tả các lược đồ con đóng bằng các bó iđêan, và các cấu xạ afin bằng các bó đại số;
- dùng hạng của các thớ thặng dư để chứng minh rằng một bó là tự do địa phương;
- tìm mọi lát cắt của các bó $\mathcal{O}(d)$ trên không gian xạ ảnh trên một vành bất kỳ;
- chứng minh rằng một bó mạch lạc trên một lược đồ con đóng của $\mathbb{P}^n$ có đủ lát cắt sau một phép xoắn.

## Kiến thức cần có

Bạn cần các Chương 1 đến 5 của cuốn sách này. Quan trọng nhất là dãy khớp của @thm:aff-exact, các lược đồ tựa compact và tựa tách (@sec:schm-qcqs), các lược đồ con đóng (@thm:fpr-closed-affine) và các cấu xạ afin (@def:mph-affine). Từ F6 bạn cần hạt nhân, đối hạt nhân và các dãy khớp của các bó (Chương 12). Từ A7, cuốn sách này dùng phép địa phương hóa, giá của một môđun và bổ đề Nakayama (Chương 2), các môđun phân bậc (Chương 9) và các môđun tự do địa phương (Chương 12). Các phân thớ đường $\mathcal{O}(d)$ của G7 (Mục 12.8) trở lại trong phần cuối.
