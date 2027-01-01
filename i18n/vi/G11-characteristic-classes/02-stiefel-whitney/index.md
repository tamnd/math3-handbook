---
title: "Các lớp Stiefel-Whitney"
source: content/G11-characteristic-classes/02-stiefel-whitney/index.md
source_hash: "1ca0b820"
translator: agent
reviewed_by: ""
---

Một phân thớ vectơ thực có thể bị xoắn theo những cách mà không một thớ riêng lẻ nào cho thấy. Dải Möbius bị lật dọc theo đường tròn của nó. Phân thớ tiếp xúc của $\mathbb{R}P^2$ không có lát cắt không triệt tiêu. Chương này đo các chỗ xoắn như thế bằng các lớp đối đồng điều. Mỗi phân thớ thực $E$ trên $X$ nhận các lớp $w_i(E) \in H^i(X; \mathbb{Z}/2)$, gọi là các lớp Stiefel-Whitney, và quy tắc $w(E \oplus F) = w(E) \, w(F)$ làm cho chúng dễ tính. @fig:swhc-pascal vẽ các lớp của phân thớ tiếp xúc của các không gian xạ ảnh thành các hàng của tam giác Pascal modulo $2$.

::: figure fig:swhc-pascal {fig=g11-swhc-pascal width=0.9}
Tam giác Pascal modulo $2$, với một ô vuông màu sẫm cho mỗi hệ số nhị thức lẻ. Hàng $n + 1$ liệt kê các hệ số của $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$, sau khi bỏ các bậc lớn hơn $n$. Các hàng $n + 1 = 2, 4, 8, 16$ chỉ có ô màu sẫm ở hai đầu, nên $w(T\mathbb{R}P^n) = 1$ với $n = 1, 3, 7, 15$.
:::

Các lớp này đến từ một phép dựng. Các đường thẳng trong các thớ của $E$ tạo thành một không gian $P(E)$ trên $X$, và định lý của Leray và Hirsch tính đối đồng điều của nó. Đối đồng điều này tự do trên $H^*(X)$, và một hệ thức bậc $k$ định nghĩa các lớp. Sau đó nguyên lý chẻ đưa mỗi câu hỏi về các tổng của các phân thớ đường, và ở đó các lớp là tích của các lớp bậc $1$.

Các lớp này trả lời những câu hỏi cũ. Không gian xạ ảnh $\mathbb{R}P^n$ khả song chỉ khi $n + 1$ là một lũy thừa của $2$, và số chiều của một đại số chia thực là một lũy thừa của $2$. Không gian $\mathbb{R}P^n$ với $n = 2^r$ không dìm được vào $\mathbb{R}^{2n-2}$. Các lớp $w_1$ và $w_2$ cho biết một phân thớ có định hướng được hay không, và nó có tầm thường trên khung $2$ chiều hay không. Các số Stiefel-Whitney của một đa tạp đóng bằng $0$ nếu đa tạp đó là một biên. Vậy $\mathbb{R}P^{2m}$ không là biên của một đa tạp compact nào.

Nếu bạn tự đọc, hãy đọc các Mục 2.2 và 2.3 trước, và đọc chứng minh của @thm:swhc-leray-hirsch một lần chỉ để nắm kế hoạch của nó. Các Mục 2.4 và 2.5 cho các công cụ và các ví dụ chính. Các Mục 2.6 đến 2.8 có thể đọc theo thứ tự bất kỳ.

## Mục tiêu

Sau chương này bạn có thể:

- tính đối đồng điều của một phân thớ bằng định lý của Leray và Hirsch;
- định nghĩa các lớp Stiefel-Whitney và tính chúng bằng công thức Whitney;
- đưa một câu hỏi về các lớp về các phân thớ đường bằng nguyên lý chẻ;
- tính $w(T\mathbb{R}P^n)$, và dùng nó để chặn các phép dìm và để quyết định tính khả song;
- phát biểu đối đồng điều của $\operatorname{Gr}_k(\mathbb{R}^\infty)$ với hệ số trong $\mathbb{Z}/2$;
- quyết định tính định hướng được bằng $w_1$ và tính tầm thường trên khung $2$ chiều bằng $w_2$;
- chứng minh bằng các số Stiefel-Whitney rằng một đa tạp không phải là một biên.

## Kiến thức cần có

Từ Chương 1 bạn cần phép phân loại các phân thớ bằng các ánh xạ vào $\operatorname{Gr}_k(\mathbb{R}^\infty)$ (@thm:clsp-classification), tính bất biến đồng luân (@thm:clsp-homotopy), các ô Schubert (@thm:clsp-schubert) và các phân thớ trên $S^2$ (@prop:clsp-over-s2). Từ G5 bạn cần [[cup-product|các tích cup]] (@thm:cup-properties), tính giao hoán phân bậc của chúng (@thm:cup-commutative), các vành của các không gian xạ ảnh (@thm:cup-projective), [[cw-complex|các phức CW]] và [[fundamental-class|lớp cơ bản]] (@thm:pdual-fundamental-class). Từ G9 bạn cần [[cobordism|cobordism]] (@def:cobd-cobordism) và các vành cổ (@thm:tubn-collar). Từ G4 bạn cần [[vector-bundle|các phân thớ vectơ]] và [[immersion|các phép dìm]] (@def:sie-immersion).
