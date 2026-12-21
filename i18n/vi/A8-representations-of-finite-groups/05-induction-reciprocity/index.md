---
title: "Cảm sinh và luật thuận nghịch Frobenius"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/index.md
source_hash: "71bbf236"
translator: agent
reviewed_by: ""
---

Nhóm $S_3$ hoán vị ba đỉnh $1, 2, 3$ của một tam giác. Nhóm con $H = \{1, (1\ 2)\}$, một bản sao của $C_2$, giữ cố định đỉnh $3$. Hai phần tử $g$ và $g'$ đưa $3$ tới cùng một đỉnh đúng khi $gH = g'H$. Vậy các đỉnh tương ứng với ba lớp kề trái $H$, $(1\ 3)H$ và $(2\ 3)H$, và $S_3$ hoán vị các lớp kề giống như nó hoán vị các đỉnh (@fig:indr-opening). Biểu diễn hoán vị trên $\mathbb{C}^3$ được dựng từ biểu diễn tầm thường của $H$, mỗi lớp kề một bản sao. Một biểu diễn bậc $1$ của một nhóm cấp $2$ cho một biểu diễn bậc $3$ của một nhóm cấp $6$. Liệu mọi biểu diễn của một nhóm con có thể lớn lên theo cách này không, và đặc trưng của kết quả là gì?

::: figure fig:indr-opening {fig=a8-indr-opening width=0.95}
Bên trái: tam giác với các đỉnh $1, 2, 3$, và lớp kề của $H = \{1, (1\ 2)\}$ đưa $3$ tới từng đỉnh. Bên phải: tác động của $(1\ 3)$ và của $(1\ 2\ 3)$ lên ba lớp kề, chính là tác động của chúng lên các đỉnh. Dưới mỗi phần tử là số lớp kề mà nó giữ cố định.
:::

Chương này dựng biểu diễn cảm sinh của A6 trong tọa độ và tính đặc trưng của nó mà không cần ma trận. Sau đó luật thuận nghịch Frobenius nói rằng phép cảm sinh và phép thu hẹp là liên hợp với nhau đối với tích trong của các đặc trưng. Nhờ nó, một đặc trưng cảm sinh từ một nhóm con nhỏ được phân tích bằng vài tích trong. Các đặc trưng hoán vị được cảm sinh từ đặc trưng tầm thường, và chuẩn của mỗi đặc trưng ấy đếm số quỹ đạo trên các cặp điểm. Phép cảm sinh cho các bảng đặc trưng của $A_4$, $S_4$, các nhóm nhị diện và nhóm $F_{20}$ cấp $20$. Các định lý của Artin và Brauer chỉ ra rằng mọi đặc trưng đều đến từ các đặc trưng của các nhóm con nhỏ. Một gói Go tính các đặc trưng cảm sinh, các đặc trưng hoán vị và các hạng.

## Mục tiêu

Sau chương này, bạn có thể:

- thu hẹp một biểu diễn và đặc trưng của nó về một nhóm con;
- viết các ma trận khối của một biểu diễn cảm sinh và tính một đặc trưng cảm sinh bằng công thức của Frobenius;
- dùng luật thuận nghịch Frobenius để phân tích một đặc trưng cảm sinh và để chặn bậc của các đặc trưng bất khả quy;
- tính một đặc trưng hoán vị và hạng của một tác động, và kiểm tra tính bắc cầu kép bằng các đặc trưng;
- dựng các bảng đặc trưng bằng cách cảm sinh từ các nhóm con abel;
- phát biểu các định lý cảm sinh của Artin và Brauer, và chứng minh định lý của Artin.

## Kiến thức cần có

Từ Chương 1, bạn cần biểu diễn (@def:rgal-representation), biểu diễn hoán vị và biểu diễn chính quy (@def:rgal-permutation, @def:rgal-regular), và các đặc trưng tuyến tính (@def:rgal-linear-character). Từ Chương 3, bạn cần đặc trưng (@def:chor-character), tích trong của các hàm lớp (@def:chor-inner-product), các hệ thức trực giao (@thm:chor-orthogonality), phép thử $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility), đồng nhất thức $\dim \operatorname{Hom}_G(V, W) = \langle \chi_V, \chi_W \rangle$ (@prop:chor-hom-dim), và các đặc trưng ảo (@def:chor-virtual). Từ A6, bạn cần [[induced-module|môđun cảm sinh]] và luật thuận nghịch Frobenius cho môđun (Chương 6). Từ A3, bạn cần [[coset|các lớp kề]] (Chương 2), [[group-action|tác động nhóm]], định lý quỹ đạo và nhóm con ổn định cùng [[burnside-lemma|bổ đề Burnside]] (Chương 4), và các định lý Sylow (Chương 5).
