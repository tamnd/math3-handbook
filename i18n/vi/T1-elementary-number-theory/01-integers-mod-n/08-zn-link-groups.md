---
title: 'Liên hệ: các phần tử khả nghịch như một nhóm'
source: content/T1-elementary-number-theory/01-integers-mod-n/08-zn-link-groups.md
source_hash: "64c3cd19"
translator: agent
reviewed_by: ""
---

Các sự kiện của chương này có một dạng ngắn trong ngôn ngữ nhóm. Mục này trình bày dạng đó cho những bạn đọc A3. Phần còn lại của tập không phụ thuộc vào nó, và mỗi chương sau tự chứng minh điều nó cần bằng đồng dư thức.

## Các phần tử khả nghịch như một nhóm {#sec:zn-units-group link=A3}

Theo @prop:zn-units-closed, tích của hai phần tử khả nghịch modulo $n$ là khả nghịch, 1 là khả nghịch, và mỗi phần tử khả nghịch có một nghịch đảo cũng khả nghịch. Phép nhân có tính kết hợp và giao hoán. Vậy $(\mathbb{Z}/n\mathbb{Z})^{\times}$ với phép nhân là một [[abelian-group|nhóm abel]] có $\varphi(n)$ phần tử, [[group-of-units|nhóm các phần tử khả nghịch]] của $\mathbb{Z}/n\mathbb{Z}$. A3 viết $U(n)$ cho nhóm này và $\mathbb{Z}/n$ cho $\mathbb{Z}/n\mathbb{Z}$ với phép cộng, cũng là một [[group|nhóm]].

Một số kết quả của chương là trường hợp riêng của các sự kiện tổng quát về nhóm.

- @prop:zn-reduced-scale nói rằng $x \mapsto ax$ hoán vị các phần tử của nhóm. Điều này đúng trong mọi nhóm, và đó là lý do mỗi hàng của một bảng nhóm chứa mỗi phần tử đúng một lần.
- Định lý Euler nói rằng $a^{\varphi(n)} = 1$ với mỗi $a$ trong một nhóm cấp $\varphi(n)$. Trong A3, định lý Lagrange về nhóm con cho thấy [[order-of-element|cấp của một phần tử]] chia hết cấp của nhóm, và do đó $g^{|G|} = e$ với mọi nhóm hữu hạn $G$. Chứng minh của @prop:euler-theorem chính là chứng minh điều này cho các nhóm abel.
- Theo @thm:zn-crt-map, ánh xạ $\rho$ gửi các phần tử khả nghịch tới các cặp phần tử khả nghịch, và nó giữ nguyên tích. Vậy nó là một [[group-isomorphism|đẳng cấu nhóm]] từ $(\mathbb{Z}/mn\mathbb{Z})^{\times}$ lên nhóm tích $(\mathbb{Z}/m\mathbb{Z})^{\times} \times (\mathbb{Z}/n\mathbb{Z})^{\times}$ khi $\gcd(m, n) = 1$.
- Chứng minh bằng cách ghép cặp của định lý Wilson đúng trong mọi nhóm abel hữu hạn: tích của mọi phần tử bằng tích của các phần tử $g$ với $g^2 = e$. @exr:zn-product-of-units và @exr:zn-gauss-product tìm tích này cho các nhóm $(\mathbb{Z}/n\mathbb{Z})^{\times}$.

Hai tên gọi không có nghĩa là hai môn học. Lý thuyết số đặt câu hỏi về các số nguyên, và lý thuyết nhóm cung cấp từ ngữ cho cấu trúc của chúng. Chương 2 hỏi khi nào $(\mathbb{Z}/n\mathbb{Z})^{\times}$ là một nhóm cyclic, tức là khi nào có một phần tử khả nghịch mà các lũy thừa của nó là mọi phần tử khả nghịch. Câu trả lời, định lý về căn nguyên thủy, đồng thời là một phát biểu về nhóm này và về các số nguyên.
