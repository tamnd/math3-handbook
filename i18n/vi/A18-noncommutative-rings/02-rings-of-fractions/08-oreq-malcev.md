---
title: "Điều kiện Malcev"
source: content/A18-noncommutative-rings/02-rings-of-fractions/08-oreq-malcev.md
source_hash: "d6a707b8"
translator: agent
reviewed_by: ""
---

Mọi miền giao hoán đều nằm trong một trường. Liệu mọi miền có nằm trong một vành chia không? Malcev cho biết câu hỏi này bắt nguồn từ cuốn sách Moderne Algebra của van der Waerden (1930), và năm 1937 ông đã trả lời nó [@malcev1937]: không. Vật cản ông tìm ra là một quy tắc về tích đúng trong mọi nhóm.

## Một quy tắc đúng trong các nhóm

Cho $a, b, c, d, x, y, u, v$ là các phần tử của một nhóm sao cho
$$ a x = b y , \qquad c x = d y , \qquad a u = b v . $$ {#eq:oreq-malcev-relations}
Quan hệ thứ nhất và thứ ba cho $b^{-1} a = y x^{-1}$ và $b^{-1} a = v u^{-1}$, nên $y x^{-1} = v u^{-1}$. Quan hệ thứ hai cho $d^{-1} c = y x^{-1}$. Do đó $d^{-1} c = v u^{-1}$, tức là
$$ c u = d v . $$ {#eq:oreq-malcev-consequence}

Các phần tử khác không của một vành chia lập thành một nhóm. Vậy nếu một miền $R$ là một vành con của một vành chia, thì tám phần tử khác không bất kỳ của $R$ thỏa @eq:oreq-malcev-relations cũng thỏa @eq:oreq-malcev-consequence. Ta gọi đây là điều kiện Malcev. Một miền cũng thỏa luật giản ước: $a b = a c$ với $a \neq 0$ kéo theo $b = c$. Định lý dưới đây chỉ ra rằng điều kiện Malcev không suy ra được từ luật giản ước.

## Ví dụ của Malcev

::: theorem thm:oreq-malcev (Định lý Malcev) {lean="none: stated without proof; Mathlib has no semigroup of Malcev"}
Cho $\Sigma$ là nửa nhóm với các phần tử sinh $a, b, c, d, x, y, u, v$ và các quan hệ @eq:oreq-malcev-relations. Khi đó $c u \neq d v$ trong $\Sigma$, và vành nửa nhóm $\mathbb{Q}[\Sigma]$, gồm các tổ hợp hệ số hữu tỉ của các phần tử của $\Sigma$, là một miền. Vậy $\mathbb{Q}[\Sigma]$ là một miền không phải là vành con của bất kỳ vành chia nào.
:::

Ở đây ta chỉ phát biểu định lý này, không chứng minh; xem [@malcev1937]. Có hai phần của chứng minh dễ mô tả. Mỗi quan hệ thay một từ độ dài $2$ bằng một từ độ dài $2$ khác. Không có quan hệ nào áp dụng được cho từ $c u$, nên $c u$ chỉ bằng chính nó, và $c u \neq d v$. Phần khó là $\mathbb{Q}[\Sigma]$ không có ước của không. Thừa nhận điều đó, giả sử $\mathbb{Q}[\Sigma]$ là một vành con của một vành chia. Tám phần tử sinh khác không và thỏa @eq:oreq-malcev-relations, nên chúng thỏa $c u = d v$, điều này sai.

Theo @thm:oreq-ore, vành $\mathbb{Q}[\Sigma]$ không phải là Ore trái, và theo @thm:oreq-jategaonkar, nó chứa một đại số tự do trên hai chữ cái. Vậy đại số tự do không phải là lý do của sự thất bại này: $k\langle x, y \rangle$ quả thật nằm trong một vành chia (@thm:oreq-free-embeds).

::: check chk:oreq-malcev

1. Kiểm tra điều kiện Malcev trong miền $\mathbb{Z}$: lấy $a = 2$, $b = 4$, $x = 6$, $y = 3$, $c = 4$, $u = 2$. Tìm $d$ và $v$ từ @eq:oreq-malcev-relations và kiểm tra @eq:oreq-malcev-consequence.
2. Chỉ ra rằng điều kiện Malcev đúng trong mọi miền Ore trái.
:::
