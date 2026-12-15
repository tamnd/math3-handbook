---
title: Tích trực tiếp và tích nửa trực tiếp
source: content/A3-groups/07-products/index.md
source_hash: "395daf86"
translator: agent
reviewed_by: ""
---

Vẽ một tam giác các mũi tên cho một phép quay $r$ cấp 3, và một tam giác thứ hai bên cạnh. Nối mỗi đỉnh của tam giác thứ nhất với một đỉnh của tam giác thứ hai bằng một nan, cho một phần tử $s$ cấp 2. Nếu các mũi tên của cả hai tam giác quay cùng chiều, như ở bên trái của @fig:sdp-opening, thì $s$ giao hoán với $r$, và đồ thị là đồ thị Cayley của $\mathbb{Z}/3 \times \mathbb{Z}/2 \cong \mathbb{Z}/6$. Nếu các mũi tên của tam giác thứ hai quay theo chiều kia, như ở bên phải, thì đi qua một nan sẽ đảo ngược phép quay: $s r s^{-1} = r^{-1}$. Đồ thị là đồ thị Cayley của $S_3$. Cả hai nhóm được xây từ cùng hai mảnh, $\mathbb{Z}/3$ và $\mathbb{Z}/2$, và chúng chỉ khác nhau ở cách mảnh thứ hai tác động lên mảnh thứ nhất.

::: figure fig:sdp-opening {fig=a3-sdp-opening width=0.85}
Hai đồ thị Cayley với các phần tử sinh $r$, nét liền, và $s$, nét đứt. Bên trái: $\mathbb{Z}/3 \times \mathbb{Z}/2$, trong đó cả hai tam giác quay cùng chiều. Bên phải: $S_3 \cong \mathbb{Z}/3 \rtimes \mathbb{Z}/2$, trong đó tam giác ngoài quay theo chiều kia, vì $s r s^{-1} = r^{-1}$.
:::

Chương này làm cho hình ảnh đó chính xác. Tích trực tiếp đặt hai nhóm cạnh nhau mà không có tương tác. Tích nửa trực tiếp cho một nhóm tác động lên nhóm kia bằng các tự đẳng cấu, như $s$ tác động lên $\langle r \rangle$ bằng phép lấy nghịch đảo. Ta nhận ra cả hai bên trong một nhóm cho trước, nhờ một nhóm con chuẩn tắc và một phần bù. Sau đó ta hỏi những tác động nào cho cùng một nhóm, và phân loại các nhóm cấp $pq$ với các số nguyên tố $p < q$. Không phải nhóm nào cũng được xây theo cách này: $\mathbb{Z}/4$ và nhóm quaternion $Q_8$ không phải là tích của các nhóm con nhỏ hơn, và chúng dẫn tới bài toán mở rộng. Chương kết thúc với tích vòng hoa, công cụ mô tả các phép đối xứng của hình lập phương trong mọi số chiều và các vị trí của khối Rubik.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong một tích trực tiếp, tìm cấp của một phần tử, và quyết định $\mathbb{Z}/m \times \mathbb{Z}/n$ có cyclic hay không;
- nhận ra một nhóm là tích trực tiếp trong của hai nhóm con chuẩn tắc;
- nhân trong một tích nửa trực tiếp $N \rtimes_\varphi H$, và nhận ra một tích như vậy từ một nhóm con chuẩn tắc và một phần bù;
- viết $D_n$, $S_n$, nhóm afin của $\mathbb{Z}/p$ và các phép đẳng cự của mặt phẳng thành các tích nửa trực tiếp;
- quyết định khi nào hai tác động cho các tích đẳng cấu, và liệt kê các nhóm cấp $pq$;
- quyết định một mở rộng có chẻ ra hay không, và phát biểu định lý Schur-Zassenhaus;
- tính toán trong một tích vòng hoa, và dùng nó để mô tả các phép đối xứng của hình lập phương và các vị trí của khối Rubik.

## Kiến thức cần có

Từ F1, bạn cần định lý phần dư Trung Hoa (@thm:chinese-remainder) và hàm phi Euler (@def:euler-phi). Từ A1, bạn cần [[orthogonal-matrix|ma trận trực giao]] (@def:orthogonal-matrix). Từ Chương 1 tới Chương 6, bạn cần [[dihedral-group|nhóm nhị diện]], các nhóm $U(n)$, [[normal-subgroup|nhóm con chuẩn tắc]] và [[quotient-group|nhóm thương]], [[automorphism|tự đẳng cấu]] và định lý đẳng cấu thứ nhất, định lý Cauchy, các định lý Sylow, và dấu của một hoán vị.
