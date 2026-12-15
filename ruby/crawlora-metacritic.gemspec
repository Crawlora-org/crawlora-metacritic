require_relative "lib/crawlora/metacritic/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-metacritic"
  spec.version = Crawlora::Metacritic::VERSION
  spec.summary = "Metacritic API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Metacritic API. Access game, movie, and TV browsing, title details, and critic and user reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=metacritic-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-metacritic", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-metacritic/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
