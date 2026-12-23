---
title: "Một đơn ánh bị mất và một toàn ánh bị mất"
source: content/A10-homological-algebra/05-ext-tor/01-exto-opening.md
source_hash: "ad72d9a9"
translator: agent
reviewed_by: ""
---

## Hai phần tử, hai lần

Bắt đầu với dãy khớp ngắn các nhóm abel
$$ 0 \to \mathbb{Z} \xrightarrow{\ 6\ } \mathbb{Z} \to \mathbb{Z}/6 \to 0 . $$ {#eq:exto-opening}
Áp dụng hai hàm tử ứng với nhóm $\mathbb{Z}/4$.

*Tích tensor.* Nó khớp phải, và ánh xạ thứ nhất trở thành phép nhân với $6$ trên $\mathbb{Z}/4$. Đây là phép nhân với $2$, nên hạt nhân của nó là $\{0, 2\}$. Một đơn ánh bị mất, và mất mát này có hai phần tử.

*Các đồng cấu từ $\mathbb{Z}/4$.* Hàm tử $\operatorname{Hom}(\mathbb{Z}/4, -)$ khớp trái. Ở đây $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}) = 0$, và $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$ có hai phần tử $0$ và $g$ với $g(1) = 3$. Vậy $g$ không nâng lên được đến $\mathbb{Z}$. Một toàn ánh bị mất, và đối hạt nhân có hai phần tử.

@fig:exto-opening cho thấy cả hai. Chúng có phải là cùng hai phần tử không?

## Đồng cấu bị mất dựng nên điều gì

Gom các cặp trong $\mathbb{Z} \times \mathbb{Z}/4$ mà trên đó hai ánh xạ đến $\mathbb{Z}/6$ trùng nhau:
$$ E = \{(y, a) \in \mathbb{Z} \times \mathbb{Z}/4 : y \equiv 3a \bmod 6\} . $$
Ánh xạ $(y, a) \mapsto a$ là toàn ánh, và hạt nhân của nó là $6\mathbb{Z}$. Vậy $E$ là một [[module-extension|mở rộng]] $0 \to \mathbb{Z} \to E \to \mathbb{Z}/4 \to 0$. Một đồng cấu $\mathbb{Z}/4 \to E$ làm nó chẻ ra là một cấu xạ nâng của $g$ đến $\mathbb{Z}$, và không có cấu xạ nào như vậy.

Nhóm $E$ là gì? Ta có $y = 3u$ với $u \equiv a \bmod 2$. Mỗi phần tử là $u(3, 1) + (0, a - u)$, và $a - u$ là chẵn. Vậy $E$ là tổng của $\mathbb{Z}$, sinh bởi $(3, 1)$, và nhóm $\{0, (0, 2)\}$ có cấp $2$. Do đó $E \cong \mathbb{Z} \oplus \mathbb{Z}/2$, và nhóm này không là $\mathbb{Z} \oplus \mathbb{Z}/4$. Toàn ánh bị mất dựng nên một nhóm mới.

## Ba câu hỏi

1. Điều gì đứng ở bên trái của $\mathbb{Z} \otimes N \to \mathbb{Z} \otimes N$, và điều gì đứng ở bên phải của $\operatorname{Hom}(M, \mathbb{Z}/6)$? Chương 4 cho các tên gọi: các hàm tử dẫn xuất trái của $\otimes$ và các hàm tử dẫn xuất phải của $\operatorname{Hom}$. Chúng là Tor (@sec:exto-tor) và Ext (@sec:exto-ext). Cả hai mất mát đều là hạt nhân của $6$ trên một nhóm $\mathbb{Z}/4$ (@ex:exto-opening).
2. Hai môđun tham gia, và ta có thể lấy giải thức của môđun thứ nhất hay môđun thứ hai. Kết quả có như nhau không?
3. Mỗi phần tử của $\operatorname{Ext}^1$ có đến từ một mở rộng không, và các phần tử của $\operatorname{Ext}^n$ mô tả điều gì? Các câu trả lời ở @sec:exto-extensions và @sec:exto-yoneda.

::: check chk:exto-opening
1. Thay $\mathbb{Z}/4$ bằng $\mathbb{Z}/5$. Hai mất mát là gì?
2. Thay $\mathbb{Z}/4$ bằng $\mathbb{Z}/6$. Tìm cả hai mất mát, và nhóm $E$ ứng với đồng nhất $g = 1$ của $\mathbb{Z}/6$.
:::
