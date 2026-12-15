---
title: 'Liên hệ: nhóm cyclic'
source: content/T1-elementary-number-theory/02-primitive-roots/08-ord-link-groups.md
source_hash: "9964a111"
translator: agent
reviewed_by: ""
---

Mục này phát biểu lại chương theo ngôn ngữ nhóm, dành cho bạn đọc A3. Các chương sau không phụ thuộc vào nó.

## Căn nguyên thủy và nhóm cyclic {#sec:ord-cyclic link=A3}

Trong [[group-of-units|nhóm các phần tử khả nghịch]] $(\mathbb{Z}/n\mathbb{Z})^{\times}$, cấp $\operatorname{ord}_n(a)$ của @def:ord-order là [[order-of-element|cấp của phần tử]] $a$, và @prop:ord-divides là một sự kiện về mọi [[group|nhóm]]: $a^m = e$ khi và chỉ khi cấp của $a$ chia hết $m$. Một nhóm là cyclic khi có một phần tử, gọi là phần tử sinh, mà mọi phần tử đều là lũy thừa của nó. Vậy một căn nguyên thủy modulo $n$ là một phần tử sinh của $(\mathbb{Z}/n\mathbb{Z})^{\times}$, và @thm:ord-which-n nói rằng:

> Nhóm $(\mathbb{Z}/n\mathbb{Z})^{\times}$ là cyclic khi và chỉ khi $n$ là 2, 4, $p^k$ hoặc $2p^k$ với một số nguyên tố lẻ $p$.

Nhiều kết quả của chương là trường hợp riêng của các sự kiện về nhóm.

- @prop:ord-order-of-power đúng trong mọi nhóm: nếu $a$ có cấp $d$, thì $a^k$ có cấp $d/\gcd(k, d)$. Vậy một nhóm cyclic [[group-order|cấp]] $m$ có đúng $\varphi(d)$ phần tử cấp $d$ với mỗi ước $d$ của $m$, và @thm:ord-sum-phi đếm các phần tử của nó theo cấp.
- Chứng minh của @prop:ord-count-of-order-d chỉ dùng hai sự kiện: nhóm là hữu hạn và abel, và $x^d = 1$ có nhiều nhất $d$ nghiệm trong nhóm. Cùng chứng minh đó cho thấy mọi nhóm con hữu hạn của tập các phần tử khác không của một trường đều là cyclic. Đây là cách các sách đại số chứng minh @thm:ord-primitive-p.
- Khi $g$ là một căn nguyên thủy, chỉ số $\operatorname{ind}_g$ là một [[group-isomorphism|đẳng cấu nhóm]] từ $(\mathbb{Z}/n\mathbb{Z})^{\times}$ với phép nhân lên $\mathbb{Z}/\varphi(n)\mathbb{Z}$ với phép cộng. Đây là nội dung của @prop:ord-index-rules. Mọi nhóm cyclic cấp $m$ đều đẳng cấu với $\mathbb{Z}/m\mathbb{Z}$ theo cách này.
- Theo @prop:ord-two-power, mỗi phần tử khả nghịch modulo $2^k$ viết được duy nhất dưới dạng $\pm 5^j$, với $k \geq 3$. Vậy $(\mathbb{Z}/2^k\mathbb{Z})^{\times}$ đẳng cấu với tích của một nhóm cyclic cấp 2 và một nhóm cyclic cấp $2^{k-2}$. Cùng với định lý phần dư Trung Hoa, $(\mathbb{Z}/n\mathbb{Z})^{\times}$ là tích của các nhóm cyclic với mọi $n$.
- Hàm Carmichael $\lambda_C(n)$ là số mũ của nhóm: số $e$ nhỏ nhất với $a^e = 1$ cho mọi phần tử. Với một nhóm abel hữu hạn, phần 3 của @prop:ord-carmichael-formula đúng một cách tổng quát, và có một phần tử có cấp bằng số mũ. Nhóm là cyclic khi và chỉ khi số mũ của nó bằng cấp của nó.

Các phần tử khả nghịch modulo một số nguyên tố $p$ cũng hành xử giống các căn phức của đơn vị. $p - 1$ phần tử khả nghịch là các nghiệm của $x^{p-1} - 1$ modulo $p$, giống như $m$ số phức $e^{2\pi i k/m}$ là các nghiệm của $x^m - 1$. Một căn nguyên thủy modulo $p$ đóng vai trò của một căn nguyên thủy bậc $(p - 1)$ của đơn vị, mà các lũy thừa của nó cho mọi căn khác.
