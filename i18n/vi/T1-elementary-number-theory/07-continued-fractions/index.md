---
title: Liên phân số
source: content/T1-elementary-number-theory/07-continued-fractions/index.md
source_hash: "2e466b81"
translator: agent
reviewed_by: ""
---

Cắt một hình chữ nhật 67 nhân 29 thành các hình vuông, mỗi hình vuông lớn nhất có thể. Vừa được hai hình vuông cạnh 29, rồi ba hình vuông cạnh 9 trong dải còn lại, rồi bốn hình vuông cạnh 2, rồi hai hình vuông cạnh 1, như trong @fig:cfr-opening. Các số đếm 2, 3, 4, 2 là các thương của thuật toán Euclid trên 67 và 29, và chúng cho
$$
\frac{67}{29} = 2 + \cfrac{1}{3 + \cfrac{1}{4 + \cfrac{1}{2}}} .
$$

::: figure fig:cfr-opening {fig=t1-cfr-opening width=0.95}
Một hình chữ nhật 67 nhân 29 được cắt thành các hình vuông theo cách tham lam: 2 hình vuông cạnh 29, 3 hình vuông cạnh 9, 4 hình vuông cạnh 2 và 2 hình vuông cạnh 1. Các số đếm là các thương riêng của $67/29 = [2; 3, 4, 2]$.
:::

Chương này nghiên cứu các khai triển như vậy. Với một số hữu tỉ, chúng là thuật toán Euclid dưới một dạng mới. Với một số vô tỉ $x$, chúng không bao giờ dừng, và các phân số chúng tạo ra là các xấp xỉ tốt nhất của $x$: chúng cho $22/7$ và $355/113$ đối với $\pi$, và các năm nhuận của lịch. Khai triển tuần hoàn khi và chỉ khi số đó là nghiệm của một phương trình bậc hai, chẳng hạn $\sqrt 2 = [1; 2, 2, 2, \dots]$. Chương 8 dùng các chu kỳ của $\sqrt d$ để giải phương trình Pell $x^2 - d y^2 = 1$.

## Mục tiêu

Sau chương này, bạn có thể:

- khai triển một số hữu tỉ và một căn bậc hai thành liên phân số, chỉ bằng số học trên các số nguyên;
- tính các phân số hội tụ $p_n/q_n$ bằng hệ thức truy hồi của chúng, và dùng chúng để giải $ax - by = 1$;
- chặn sai số $|x - p_n/q_n|$, và quyết định bằng tiêu chuẩn Legendre một phân số có là phân số hội tụ hay không;
- tìm phân số tốt nhất có mẫu số bị chặn, như với $\pi$ và với lịch;
- chứng minh rằng các khai triển tuần hoàn chính là các khai triển của các số vô tỉ bậc hai.

## Kiến thức cần có

Từ F1, bạn cần [[euclidean-algorithm|thuật toán Euclid]] (@alg:euclid), [[bezout-identity|đẳng thức Bézout]], [[irrational-number|các số vô tỉ]] (@def:pf-rational), [[fibonacci-number|các số Fibonacci]] và [[pigeonhole-principle|nguyên lý chuồng bồ câu]] (@cor:card-pigeonhole). @sec:cfr-infinite dùng giới hạn của một dãy theo nghĩa giải tích ở phổ thông, và @sec:cfr-periodic dùng số liên hợp $a - b\sqrt d$ của $a + b \sqrt d$.
