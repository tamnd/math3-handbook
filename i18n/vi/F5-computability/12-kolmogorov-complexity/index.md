---
title: "Độ phức tạp Kolmogorov"
source: content/F5-computability/12-kolmogorov-complexity/index.md
source_hash: "268fa098"
translator: agent
reviewed_by: ""
---

Có những xâu có mô tả ngắn và có những xâu thì không. Xâu $0101 \cdots 01$ độ dài $64$ là “$01$ ba mươi hai lần”, nhưng một xâu gồm $64$ lần tung đồng xu hầu như luôn không có mô tả nào ngắn hơn nó đáng kể. Chương này đo một xâu bằng độ dài của chương trình ngắn nhất in ra nó.

::: figure fig:kolm-opening {fig=f5-kolm-opening width=1.0}
Ba xâu độ dài $64$: một mẫu lặp, $64$ chữ số nhị phân đầu tiên của $\pi$, và $64$ bit lấy từ SHA-256 thay cho các lần tung đồng xu. Bên phải là độ dài của chương trình ngắn nhất cho mỗi xâu trong ngôn ngữ nhỏ $D$ của @sec:kolm-descriptions. $D$ tìm ra mẫu lặp và không gì khác, nên $\pi$ tốn ngang với các lần tung đồng xu.
:::

Độ đo này chỉ phụ thuộc vào máy sai khác một hằng số, và hầu hết các xâu đều không nén được. Nghịch lý Berry cho thấy độ đo này không tính được, và nó cho định lý bất toàn của Chaitin. Gói Go là `examples/F5/kolm`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa $C(x)$ và chứng minh định lý bất biến;
- đếm các chương trình để chứng tỏ rằng hầu hết các xâu đều gần như không nén được;
- chứng minh rằng $C$ không tính được nhưng tính được từ trên;
- chứng minh định lý bất toàn của Chaitin;
- định nghĩa $K(x)$ và $\Omega$, và quyết định bài toán dừng từ các bit của $\Omega$;
- chứng minh các chặn dưới bằng các xâu không nén được.

## Kiến thức cần có

Máy Turing và Pal (@def:turm-machine, @prop:turm-palindromes), hàm phổ dụng (@thm:halt-universal), phép đan xen (@alg:halt-dovetail), các tập c.e. (@thm:cenum-equivalent-forms) và tính đầy đủ $\Sigma_1$ (@thm:ginc-sigma-one-complete). Bất đẳng thức Kraft của D12 (@prop:grd-kraft) được nhắc lại trong @sec:kolm-prefix.
