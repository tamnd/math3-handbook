---
title: Nhóm con, lớp kề và định lý Lagrange
source: content/A3-groups/02-subgroups-cosets/index.md
source_hash: "fc5632e4"
translator: agent
reviewed_by: ""
---

Bên trong tám phép đối xứng của một hình vuông có những nhóm nhỏ hơn: bốn phép quay, hai bước giữ cố định một đường chéo, phép quay nửa vòng cùng với phần tử đơn vị. @fig:cos-opening vẽ cả mười nhóm như vậy, mỗi nhóm là các phép đối xứng mà nó giữ trên một hình vuông nhỏ, và nối mỗi nhóm với các nhóm lớn hơn chứa nó. Mỗi nhóm đó có 1, 2, 4 hoặc 8 phần tử. Không có nhóm nào bên trong $D_4$ có 3, 5, 6 hoặc 7 phần tử, và chương này giải thích tại sao.

::: figure fig:cos-opening {fig=a3-cos-opening width=0.95}
Mười nhóm con của $D_4$. Các hàng chứa các cấp 8, 4, 2 và 1. Một hình vuông nhỏ cho thấy các phép đối xứng của mỗi nhóm con. Nó có một đường nét đứt cho mỗi trục phản xạ, một hình thoi tô đặc ở tâm cho phép quay một phần tư vòng $r$, và một hình thấu kính tô đặc cho phép quay nửa vòng $r^2$ khi không có $r$. Một đoạn thẳng nối một nhóm con với một nhóm con lớn hơn chứa nó mà không có nhóm con nào ở giữa.
:::

Một nhóm nằm bên trong một nhóm là một nhóm con. Một nhóm con $H$ của một nhóm hữu hạn $G$ cắt $G$ thành các mảnh có cùng kích thước, các lớp kề của nó, và vì vậy $|H|$ chia hết $|G|$. Đây là định lý Lagrange. Nó cho biết cấp của mỗi phần tử là một ước của $|G|$. Nó chứng minh định lý Fermat nhỏ và định lý Euler của F1 trong hai dòng, và nó cho thấy một nhóm có cấp nguyên tố là nhóm cyclic.

Trước hết chương này định nghĩa nhóm con và nhóm con sinh bởi một tập. Nó tìm mọi nhóm con của một nhóm cyclic, và vẽ các nhóm dưới dạng đồ thị Cayley, với nhóm quaternion là một ví dụ mới. Sau đó nó định nghĩa lớp kề, chứng minh định lý Lagrange và các hệ quả của định lý này, và cho thấy mệnh đề đảo sai với các phép quay của một tứ diện. Chương kết thúc với dàn tất cả các nhóm con, mà một chương trình ngắn tính được.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra một tập con của một nhóm có phải là một nhóm con hay không, và tìm nhóm con sinh bởi một tập;
- liệt kê các nhóm con của một nhóm cyclic, mỗi nhóm con ứng với một ước của cấp của nhóm;
- vẽ đồ thị Cayley của một nhóm nhỏ từ một tập phần tử sinh, và đọc các tích từ đồ thị đó;
- tính các lớp kề trái và lớp kề phải của một nhóm con và chỉ số của nó;
- dùng định lý Lagrange để chặn cấp của các phần tử và các nhóm con, và để chứng minh các định lý của Fermat và Euler;
- chứng minh rằng $A_4$ không có nhóm con cấp 6;
- tính và vẽ dàn các nhóm con của một nhóm nhỏ, và đếm $|HK|$ bằng công thức tích.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation|quan hệ tương đương]], các [[equivalence-class|lớp tương đương]] và các [[partition|phân hoạch]] của chúng, và [[partial-order|thứ tự bộ phận]] cùng với [[hasse-diagram|biểu đồ Hasse]] của chúng (Chương 6). Bạn cũng cần thuật toán chia, [[greatest-common-divisor|ước chung lớn nhất]] và [[bezout-identity|đẳng thức Bézout]] (Chương 8), cùng với [[residue-class|lớp đồng dư]], [[euler-phi|hàm phi Euler]], [[fermat-little-theorem|định lý Fermat nhỏ]] và [[euler-theorem|định lý Euler]] (Chương 9). Từ A1 bạn cần [[subspace|không gian con]] (Chương 4) và [[determinant|định thức]] (Chương 7). Từ Chương 1 bạn cần [[group|nhóm]], [[order-of-element|cấp của một phần tử]], các [[dihedral-group|nhóm nhị diện]] và các [[symmetric-group|nhóm đối xứng]].
