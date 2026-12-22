---
title: "Dạng Killing và các tiêu chuẩn Cartan"
source: content/A9-lie-algebras/04-killing-form/index.md
source_hash: "633f4e0d"
translator: agent
reviewed_by: ""
---

Mỗi phần tử $x$ của một đại số Lie $L$ tác động lên $L$ bằng ánh xạ tuyến tính $\operatorname{ad} x$. Với hai phần tử, số $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ xác định một dạng song tuyến tính đối xứng trên $L$. Ta tính được nó từ một bảng các móc (@fig:kill-opening).

::: figure fig:kill-opening {fig=a9-kill-opening width=0.55}
Ma trận của dạng $\kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ trên $\mathfrak{sl}_2$ trong cơ sở $e$, $h$, $f$. Ba phần tử khác không của nó được tô đậm. Định thức là $-128$.
:::

Cartan đã chỉ ra rằng một dạng này quyết định hai câu hỏi trong đặc số $0$. Nó cho biết $L$ có giải được không, và $L$ có nửa đơn không. Khi đó các đại số nửa đơn tách thành các iđêan đơn, và mọi phép suy dẫn của chúng là trong.

## Mục tiêu

Sau chương này, bạn có thể:

- tính dạng Killing của một đại số Lie từ các móc của nó, và tìm căn của dạng ấy và, trên $\mathbb{R}$, ký số của nó;
- chứng minh rằng một dạng vết là bất biến, và rằng không gian trực giao của một iđêan là một iđêan;
- suy ra các dạng Killing của $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$ từ vết của $z \mapsto azb$;
- chứng minh các tiêu chuẩn Cartan cho tính giải được và cho tính nửa đơn từ bổ đề vết;
- tách một đại số Lie nửa đơn thành các iđêan đơn của nó, và liệt kê mọi iđêan của nó;
- chứng minh rằng mọi phép suy dẫn của một đại số Lie nửa đơn là trong;
- dùng ký số để chỉ ra rằng hai đại số Lie thực không đẳng cấu.

## Kiến thức cần có

Từ Chương 1 bạn cần iđêan, tâm $Z(L)$, đại số dẫn xuất $[L, L]$, đại số Lie đơn, môđun và phép suy dẫn. Bạn cũng cần các đại số $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$. Từ Chương 3 bạn cần [[solvable-lie-algebra|đại số Lie giải được]], [[engel-theorem|định lý Engel]], [[lie-theorem-solvable|định lý Lie]] và [[semisimple-lie-algebra|đại số Lie nửa đơn]]. Từ A2 bạn cần [[bilinear-form|dạng song tuyến tính]], [[nondegenerate-form|dạng không suy biến]] và [[signature|ký số]] (Chương 10), phép phức hóa (Chương 11), và phân tích Jordan-Chevalley (Chương 5).

## Quy ước

Mọi đại số Lie và mọi môđun trong chương này có số chiều hữu hạn. Từ Mục 4.4 trở đi, $k$ là một trường con của $\mathbb{C}$, chẳng hạn $\mathbb{Q}$, $\mathbb{R}$ hoặc $\mathbb{C}$. Các định lý ấy cũng đúng trên mọi trường có đặc số $0$, với một bao đóng đại số ở chỗ của $\mathbb{C}$. Trong các Mục 4.1 đến 4.3 ta nêu tên trường mỗi lần.
