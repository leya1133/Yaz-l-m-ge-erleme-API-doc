# Seçilen OpenAPI işlemleri

## GET /orgs/{org}/repos

repos/list-for-org

Lists repositories for the specified organization.

> [!NOTE]
> In order to see the `security_and_analysis` block for a repository you must have admin permissions for the repository or be an owner or security manager for the organization that owns the repository. For more information, see "[Managing security managers in your organization](https://docs.github.com/organizations/managing-peoples-access-to-your-organization-with-roles/managing-security-managers-in-your-organization)."

| Parametre | Konum | Zorunlu | Tip | Enum | Varsayılan | Minimum | Maksimum | Açıklama |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| org | path | True | string | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | The organization name. The name is not case sensitive. |
| type | query | False | string | ['all', 'public', 'private', 'forks', 'sources', 'member'] | all | Tanımlanmamış | Tanımlanmamış | Specifies the types of repositories you want returned.  - `all`: All repositories the caller can access in the organization. - `public`: Public repositories. - `private`: Private repositories. - `forks`: Repositories that are forks of another repository. - `sources`: Repositories that are not forks. - `member`: Repositories that the authenticated user has access to through direct collaboration or organization permissions, such as team membership or organization ownership.  These filters can overlap. For example, a fork can be public or private, and either a fork or a source repository can be returned by `member`. Only one `type` value can be specified per request. All results are subject to the caller's access permissions.  For more information, see "[Repository terminology](https://docs.github.com/repositories/creating-and-managing-repositories/about-repositories#repository-terminology)." |
| sort | query | False | string | ['created', 'updated', 'pushed', 'full_name'] | created | Tanımlanmamış | Tanımlanmamış | The property to sort the results by. |
| direction | query | False | string | ['asc', 'desc'] | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | The order to sort by. Default: `asc` when using `full_name`, otherwise `desc`. |
| per_page | query | False | integer | Tanımlanmamış | 30 | Tanımlanmamış | Tanımlanmamış | The number of results per page (max 100). For more information, see "[Using pagination in the REST API](https://docs.github.com/rest/using-the-rest-api/using-pagination-in-the-rest-api)." |
| page | query | False | integer | Tanımlanmamış | 1 | Tanımlanmamış | Tanımlanmamış | The page number of the results to fetch. For more information, see "[Using pagination in the REST API](https://docs.github.com/rest/using-the-rest-api/using-pagination-in-the-rest-api)." |

| HTTP | Açıklama | İçerik türleri | JSON şeması ve örnekler |
| --- | --- | --- | --- |
| 200 | Response | application/json | documentation.json |

İstek gövdesi: Tanımlanmamış

## GET /repos/{owner}/{repo}

repos/get

The `parent` and `source` objects are present when the repository is a fork. `parent` is the repository this repository was forked from, `source` is the ultimate source for the network.

When present and non-empty, `temp_clone_token` is a temporary credential for read-only Git access to this repository. It expires five minutes after generation and cannot be used to push changes. Treat this value as sensitive and avoid recording it in logs.

> [!NOTE]
> - In order to see the `security_and_analysis` block for a repository you must have admin permissions for the repository or be an owner or security manager for the organization that owns the repository. For more information, see "[Managing security managers in your organization](https://docs.github.com/organizations/managing-peoples-access-to-your-organization-with-roles/managing-security-managers-in-your-organization)."
> - To view merge-related settings, you must have the `contents:read` and `contents:write` permissions.

| Parametre | Konum | Zorunlu | Tip | Enum | Varsayılan | Minimum | Maksimum | Açıklama |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| owner | path | True | string | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | The account owner of the repository. The name is not case sensitive. |
| repo | path | True | string | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | The name of the repository without the `.git` extension. The name is not case sensitive. |

| HTTP | Açıklama | İçerik türleri | JSON şeması ve örnekler |
| --- | --- | --- | --- |
| 200 | Response | application/json | documentation.json |
| 403 | Forbidden | application/json | documentation.json |
| 404 | Resource not found | application/json | documentation.json |
| 301 | Moved permanently | application/json | documentation.json |

İstek gövdesi: Tanımlanmamış

## GET /users/{username}

users/get-by-username

Provides publicly available information about someone with a GitHub account.

If the specified user has a [private profile](https://docs.github.com/account-and-profile/concepts/personal-profile#private-profiles), the `followers` and `following` values are `0` unless the request is authenticated as that user. A request authenticated as the specified user returns the actual values even if the token has no OAuth scopes.

The `events_url` value is a URI template. Replace `{/privacy}` with `/public` to retrieve only public events. Omit it to retrieve public events and, when authenticated as the user, private events. For more information, see "[List events for the authenticated user](https://docs.github.com/rest/activity/events#list-events-for-the-authenticated-user)."

If you are requesting information about an [Enterprise Managed User](https://docs.github.com/enterprise-cloud@latest/admin/managing-iam/understanding-iam-for-enterprises/about-enterprise-managed-users), or a GitHub App bot that is installed in an organization that uses Enterprise Managed Users, your requests must be authenticated as a user or GitHub App that has access to the organization to view that account's information. If you are not authorized, the request will return a `404 Not Found` status.

The `email` key in the following response is the publicly visible email address from your GitHub [profile page](https://github.com/settings/profile). When setting up your profile, you can select a primary email address to be public which provides an email entry for this endpoint. If you do not set a public email address for `email`, then it will have a value of `null`. You only see publicly visible email addresses when authenticated with GitHub. For more information, see [Authentication](https://docs.github.com/rest/guides/getting-started-with-the-rest-api#authentication).

The Emails API enables you to list all of your email addresses, and toggle a primary email to be visible publicly. For more information, see [Emails API](https://docs.github.com/rest/users/emails).

| Parametre | Konum | Zorunlu | Tip | Enum | Varsayılan | Minimum | Maksimum | Açıklama |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| username | path | True | string | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | Tanımlanmamış | The handle for the GitHub user account. |

| HTTP | Açıklama | İçerik türleri | JSON şeması ve örnekler |
| --- | --- | --- | --- |
| 200 | Response | application/json | documentation.json |
| 404 | Resource not found | application/json | documentation.json |

İstek gövdesi: Tanımlanmamış
