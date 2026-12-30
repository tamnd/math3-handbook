---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/summary.md
source_hash: "4169a314"
translator: agent
reviewed_by: ""
---

- Trong một mệnh đề, hai phần tử bất kỳ đều bằng nhau, và một tập hợp có các kiểu đường là các mệnh đề. Một mệnh đề có một phần tử thì co rút được, và mọi mệnh đề đều là một tập hợp (@prop:ntyp-prop-characterization). Việc là một mệnh đề hay là một tập hợp là một mệnh đề (@lem:ntyp-isprop-prop).
- Hai mệnh đề có các ánh xạ theo cả hai chiều thì tương đương với nhau, và khi có tính đơn trị thì chúng bằng nhau (@prop:ntyp-prop-extensionality).
- Trong một kiểu $\Sigma$ trên một họ các mệnh đề, một đường là một đường giữa các thành phần thứ nhất (@prop:ntyp-subtype-paths). Một phép nhúng làm cho mọi $\mathrm{ap}_f$ đều là một tương đương, và điều này mạnh hơn tính đơn ánh (@def:ntyp-embedding).
- Một quan hệ phản xạ gồm các mệnh đề và kéo theo đẳng thức làm cho một kiểu trở thành một tập hợp (@thm:ntyp-relation-set). Một kiểu có đẳng thức quyết định được là một tập hợp (@thm:ntyp-hedberg). Chứng minh nhờ một ánh xạ hằng không dùng tính ngoại diên của hàm.
- Các bậc bắt đầu từ $-2$: các kiểu co rút được là các $(-2)$-kiểu, và $A$ là một $(n+1)$-kiểu khi các kiểu đường của nó là các $n$-kiểu (@def:ntyp-n-type). Bậc $n$ ở đây là mức h bằng $n + 2$ trong F7.
- Mỗi bậc nằm trong bậc tiếp theo (@prop:ntyp-cumulative) và đóng dưới việc lấy cái co rút, dưới các tương đương, $\Sigma$ và $\Pi$. Kiểu $\mathrm{isTrunc}_n(A)$ là một mệnh đề (@thm:ntyp-closure).
- Khi có tính đơn trị, các $n$-kiểu của $\mathcal{U}_i$ tạo thành một $(n+1)$-kiểu $\mathcal{U}_i^{\leq n}$ của $\mathcal{U}_{i+1}$, và với $n = -2$ kiểu này co rút được (@thm:ntyp-type-of-types). Với $n \ge -1$, một ánh xạ là $n$-chặt cụt khi các ánh xạ của nó trên các đường là $(n-1)$-chặt cụt (@prop:ntyp-truncated-maps). Vậy một ánh xạ là một phép nhúng khi và chỉ khi các thớ của nó là các mệnh đề (@cor:ntyp-embedding-fibres).
- Với $n \ge -1$, một kiểu là một $n$-kiểu khi và chỉ khi các không gian vòng chiều $n + 1$ của nó co rút được tại mọi điểm (@prop:ntyp-loop-criterion).
- Không hàm nào cho $\neg\neg A \to A$ với mọi kiểu của một vũ trụ, và do đó không hàm nào cho $A + \neg A$ với mọi kiểu ấy (@thm:ntyp-no-naive-negation, @cor:ntyp-no-naive-lem).
- Luật bài trung cho mệnh đề và phép hạ bậc vũ trụ cho mệnh đề là các giả thiết được nêu tên $\mathrm{LEM}_i$ và $\mathrm{PR}_i$, ở các cấp vũ trụ xác định (@def:ntyp-lem, @def:ntyp-resizing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{N}_{-2}$ | kiểu của các bậc, với bậc thấp nhất $-2$ và một hàm liền sau | @sec:ntyp-hierarchy |
| $\mathrm{isTrunc}_n(A)$ | kiểu phát biểu rằng $A$ là một $n$-kiểu | @sec:ntyp-hierarchy |
| $\mathcal{U}_i^{\leq n}$ | kiểu của các $n$-kiểu của $\mathcal{U}_i$, một kiểu của $\mathcal{U}_{i+1}$ | @sec:ntyp-universe |
| $\mathrm{hProp}_{\mathcal{U}_i}$ | kiểu của các mệnh đề của $\mathcal{U}_i$ | @sec:ntyp-propositions |
| $\mathrm{isEmb}(f)$ | kiểu phát biểu rằng mỗi $\mathrm{ap}_f$ là một tương đương | @sec:ntyp-subtypes |
| $\mathrm{inj}(f)$ | kiểu của các ánh xạ từ $f(x) = f(y)$ tới $x = y$ với mọi $x, y$ | @sec:ntyp-subtypes |
| $\mathrm{LEM}_i$ | luật bài trung cho các mệnh đề của $\mathcal{U}_i$ | @sec:ntyp-logic |
| $\mathrm{PR}_i$ | phép hạ bậc vũ trụ cho mệnh đề, từ $\mathcal{U}_{i+1}$ xuống $\mathcal{U}_i$ | @sec:ntyp-logic |
