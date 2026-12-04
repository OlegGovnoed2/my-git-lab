import jenkins.model.Jenkins
import hudson.security.HudsonPrivateSecurityRealm
import hudson.security.FullControlOnceLoggedInAuthorizationStrategy
import org.jenkinsci.plugins.workflow.job.WorkflowJob
import org.jenkinsci.plugins.workflow.cps.CpsFlowDefinition
def j=Jenkins.get()
def realm=new HudsonPrivateSecurityRealm(false)
realm.createAccount("oleg",System.getenv("LAB_JENKINS_PASSWORD"))
j.setSecurityRealm(realm)
def auth=new FullControlOnceLoggedInAuthorizationStrategy()
auth.setAllowAnonymousRead(false)
j.setAuthorizationStrategy(auth)
def job=j.getItem('django-deploy') ?: j.createProject(WorkflowJob,'django-deploy')
job.setDefinition(new CpsFlowDefinition(new File('/training/source/Jenkinsfile').text,true))
job.save()
j.save()

